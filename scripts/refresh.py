"""Refresh LUOseu's public, merged pull requests without changing the curated links."""

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from update_list import update_list

AUTHOR = "LUOseu"
QUERY = f"author:{AUTHOR} is:pr is:public is:merged -user:{AUTHOR}"
API = "https://api.github.com"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "merged.json"


def api(path):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("Set GITHUB_TOKEN before running refresh.py")
    request = Request(API + path, headers={
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "User-Agent": "LUOseu-profile",
    })
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def search():
    items = []
    total = None
    for page in range(1, 11):
        params = urlencode(dict(q=QUERY, sort="created", order="asc", per_page=100, page=page))
        result = api("/search/issues?" + params)
        if total is None:
            total = result["total_count"]
        if (result["incomplete_results"] is not False or not 1 <= total <= 1000
                or result["total_count"] != total
                or len(result["items"]) != min(100, total - len(items))):
            raise RuntimeError("Empty, incomplete or changing GitHub search. Keeping previous data.")
        items.extend(result["items"])
        if len(items) == total:
            return items
    raise RuntimeError("GitHub search exceeded its 1,000-result limit.")


def collect():
    public = {}
    seen = set()
    rows = []
    for item in search():
        if item["user"]["login"].casefold() != AUTHOR.casefold():
            continue
        url = item["repository_url"]
        repo = url.removeprefix(API + "/repos/")
        number = item["number"]
        if (not re.fullmatch(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+", repo)
                or repo.split("/")[1] in (".", "..") or url != API + "/repos/" + repo
                or type(number) is not int or number < 1):
            raise ValueError("Malformed repository or pull request number.")
        if repo.split("/")[0].casefold() == AUTHOR.casefold():
            continue
        key = (repo.casefold(), number)
        if key in seen:
            raise RuntimeError("GitHub search returned duplicate results.")
        seen.add(key)
        if repo not in public:
            meta = api(f"/repos/{repo}")
            if meta["full_name"].casefold() != repo.casefold():
                raise RuntimeError("Repository renamed during search. Retry later.")
            public[repo] = meta["private"] is False and meta["visibility"] == "public"
        if not public[repo]:
            continue

        # Some search responses omit merged_at. Never substitute closed_at.
        stamp = item["pull_request"].get("merged_at")
        if not stamp:
            pr = api(f"/repos/{repo}/pulls/{number}")
            if (pr["merged"] is not True or pr["user"]["login"].casefold() != AUTHOR.casefold()
                    or pr["base"]["repo"]["full_name"].casefold() != repo.casefold()):
                raise RuntimeError("Pull request no longer matches the search.")
            stamp = pr["merged_at"]
        merged = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        if merged.tzinfo is None:
            raise ValueError("GitHub returned a merge time without a timezone.")
        rows.append((merged.astimezone(timezone.utc), repo, number, item["title"]))
    return [{"repo": repo, "id": number, "merged": merged.date().isoformat(), "title": title}
            for merged, repo, number, title in sorted(rows, reverse=True)]


def main():
    rows = collect()
    previous = json.loads(OUTPUT.read_text(encoding="utf-8")) if OUTPUT.exists() else []
    keys = {(r["repo"].casefold(), r["id"]) for r in rows}
    if not rows or any((r["repo"].casefold(), r["id"]) not in keys for r in previous):
        raise RuntimeError("Missing previously merged PRs. Verify removals or renames manually.")
    update_list(rows)
    rows = [{k: row[k] for k in ("repo", "id", "merged")} for row in rows]
    if rows != previous:
        with NamedTemporaryFile("w", dir=OUTPUT.parent, encoding="utf-8", delete=False) as f:
            json.dump(rows, f, indent=2)
            f.write("\n")
        Path(f.name).replace(OUTPUT)
    print(f"Verified {len(rows)} public merged pull requests.")


if __name__ == "__main__":
    main()
