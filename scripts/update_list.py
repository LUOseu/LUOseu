"""Insert new merged PRs above the original hand-written entries in the disclosure."""
import re
from pathlib import Path
from string import punctuation

README = Path(__file__).resolve().parents[1] / "README.md"
BEGIN = "<!-- recent-merges:start -->"
END = "<!-- recent-merges:end -->"
LINK = re.compile(r"\(https://github\.com/([a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+)/pull/(\d+)\)")


def plain(text):
    # Keep PR titles out of the Markdown/HTML syntax of the profile.
    text = " ".join(text.split())
    if len(text) > 140:
        text = text[:139] + "…"
    return "".join(f"&#{ord(ch)};" if ch in punctuation else ch for ch in text)


def render_list(md, rows):
    if md.count(BEGIN) != 1 or md.count(END) != 1:
        raise ValueError("Missing or repeated recent-merges markers")
    top, tail = md.split(BEGIN)
    _, bottom = tail.split(END)
    known = {(repo.casefold(), int(n)) for repo, n in LINK.findall(top + bottom)}
    other = [(r["repo"], r["id"], r["title"]) for r in rows
             if (r["repo"].casefold(), r["id"]) not in known]
    # The search link below the disclosure always points to the complete history.
    shown = other[:20]
    lines = []
    for repo, number, title in shown:
        name = plain(repo.split("/")[1])
        url = f"https://github.com/{repo}/pull/{number}"
        lines.append(f"- **[{name} #{number}]({url})** — {plain(title)}")
    n = len(LINK.findall(bottom)) + len(lines)
    top, changes = re.subn(r"<summary>\d+ more merged pull requests</summary>",
                           f"<summary>{n} more merged pull requests</summary>", top)
    if changes != 1:
        raise ValueError("Expected one PR summary")
    block = "\n\n" + "\n".join(lines) + "\n\n" if lines else "\n"
    return top + BEGIN + block + END + bottom


def update_list(rows):
    before = README.read_text(encoding="utf-8")
    after = render_list(before, rows)
    if after != before:
        README.write_text(after, encoding="utf-8")
