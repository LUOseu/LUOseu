"""Typeset the terminal in SVG from local profile text, ASCII and public PR data."""
import json
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)

def read(name):
    return json.loads((ROOT / 'data' / (name + '.json')).read_text(encoding='utf-8'))

PROFILE = read('profile')
MERGES = read('merged')
TODAY = date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else datetime.now(timezone.utc).date()
DATES = Counter(date.fromisoformat(row['merged']) for row in MERGES)
REPOS = Counter(row['repo'] for row in MERGES)
N = len(MERGES)
if not N or max(DATES)>TODAY:
    raise ValueError('Check that the date is on or after the latest merge.')
if len(set((x['repo'].casefold(),x['id']) for x in MERGES))!=N:
    raise ValueError('Duplicate PR')
def recent(days):
    return sum(v for day,v in DATES.items() if 0 <= (TODAY-day).days < days)

SEGMENTS = [
    ('SGLang-Omni', REPOS['sgl-project/sglang-omni'], '#3984d8'),
    ('Automodel', REPOS['NVIDIA-NeMo/Automodel'], '#e7bf46'),
    ('SpecForge', REPOS['sgl-project/SpecForge'], '#30b99a')]
SEGMENTS.append(('Other',N-sum(v for _,v,_ in SEGMENTS),'#a477e7'))

dark = dict(bg='#0d1117',bar='#161b22',edge='#30363d',muted='#9ba6b3',key='#ffa657',
            val='#a5d6ff',blue='#58a6ff',green='#3fb950',violet='#d2a8ff',dots='#424c59',
            art='#f3f6ff',txt='#dce6f2',on='#0d1117')
light = dict(bg='#ffffff',bar='#f6f8fa',edge='#d0d7de',muted='#59636e',key='#953800',
             val='#0a3069',blue='#0969da',green='#1a7f37',violet='#8250df',dots='#b3bfca',
             art='#101825',txt='#24292f',on='#ffffff')

def render(theme, compact=False):
    c = dark if theme=='dark' else light
    W,H=(540,654) if compact else (980,540)
    end=W-20
    svg=[]
    put=svg.append
    def box(x,y,w,h,fill,r=0,extra=''):
        put(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{c.get(fill,fill)}" {extra}/>')
    def line(x,y,xx,yy,col='edge',width=1,extra=''):
        if x>xx: return
        put(f'<path d="M{x:g} {y:g}L{xx:g} {yy:g}" stroke="{c[col]}" stroke-width="{width:g}" {extra}/>')
    def dot(x,y,r,fill,extra=''):
        put(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{c.get(fill,fill)}" {extra}/>')
    def label(x,y,t,col='val',sz=14,anchor='start',bold=False,extra=''):
        body=escape(str(t))
        put(f'<text x="{x:g}" y="{y:g}" font-size="{sz:g}" text-anchor="{anchor}" fill="{c[col]}" font-weight="{700 if bold else 400}" {extra}>{body}</text>')
    def section(x,y,t):
        label(x,y,t,'violet',16 if compact else 14.5,bold=True)
        line(x+len(t)*(9.8 if compact else 8.85)+12,y-4,end,y-4)
    def pair(x,y,xx,key,value,sz=None):
        sz=sz or (16 if compact else 14)
        k=key+':'
        unit=sz*.605
        label(x,y,k,'key',sz)
        label(xx,y,value,'val',sz,'end')
        start=x+len(k)*unit+8
        stop=xx-len(str(value))*unit-8
        if stop-start>=5:
            line(start,y-1.6,stop,y-1.6,'dots',1.8,'stroke-linecap="round" stroke-dasharray=".1 7.3"')
    def who(x,y,sz,prompt=False):
        tokens=[('LUO','blue'),('@','muted'),('seu','green')]
        if prompt:tokens.append((':~$','muted'))
        pos=x
        for txt,col in tokens:
            label(pos,y,txt,col,sz,bold=not prompt)
            pos+=len(txt)*sz*.603
        return pos
    def portrait(x,y,w,h):
        art=read('portrait-'+theme)
        dx=w/art['columns']
        dy=h/len(art['rows'])
        font=dx/.6001
        put(f'<g font-family="Liberation Mono, Consolas, Menlo, monospace" font-size="{font:.4f}" fill="{c["art"]}" font-weight="700" xml:space="preserve">')
        for i,row in enumerate(art['rows']):
            if not row: continue
            start,runs=row
            text=''.join(f'<tspan fill-opacity="{b/10:g}">{escape(t)}</tspan>' for b,t in runs)
            put(f'<text x="{x+dx*start:.2f}" y="{y+dy*(i+.83):.2f}">{text}</text>')
        put('</g>')

    put(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description">')
    put(f'<title id="title">{escape(PROFILE["name"])} · {escape(PROFILE["user"])} on GitHub</title>')
    put(f'<desc id="description">ASCII portrait. {N} merged upstream pull requests in {len(REPOS)} public repositories as of {TODAY}. {escape(PROFILE["focus"])}. WeChat {escape(PROFILE["wechat"])}.</desc>')
    put("""<style>
svg {font-family:'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace}
@media (prefers-reduced-motion:no-preference) {
 @keyframes caret{0%,49%{opacity:1}50%,100%{opacity:0}}
 @keyframes breathe{0%,100%{opacity:1}50%{opacity:.36}}
 .cursor{animation:caret 1.15s steps(1,end) infinite}
 .status{animation:breathe 2.8s ease-in-out infinite}
}
</style>""")
    put(f'<defs><clipPath id="window"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="11"/></clipPath></defs>')
    box(.5,.5,W-1,H-1,'bg',12,f'stroke="{c["edge"]}"')
    put('<g clip-path="url(#window)">')
    box(0,0,W,35,'bar')
    line(0,35,W,35)
    for i,cl in enumerate(['#ff5f56','#ffbd2e','#27c93f']):dot(20+18*i,17.5,5.25,cl)
    label(W/2,22,'LUO@seu — ~/profile — zsh','muted',13.5 if compact else 12.5,'middle')
    dot(W-66,17.5,3.8,'green','class="status"')
    label(W-16,22,'ready','muted',12.5 if compact else 11.5,'end')
    box(0,H-35,W,35,'bar')
    line(0,H-35,W,H-35)
    box(14,H-28,76,21,'green',4)
    label(52,H-13,'[0] main','on',12,'middle',True)
    cur=who(103,H-13,13,True)
    box(cur+6,H-24,7.4,14,'blue',1,'class="cursor"')
    tail= str(TODAY)+'  │  UTC' if compact else f'{TODAY} UTC  │  UTF-8  │  github.com/{PROFILE["user"]}'
    label(W-16,H-13,tail,'muted',13 if compact else 12,'end')
    put('</g>')

    if compact:
        portrait(15,46,174,204)
        line(198,53,198,248)
        x=213
        edge=who(x,75,18)
        line(edge+12,70,end,70)
        for i,(k,v) in enumerate([('Name','name'),('Role','role'),('School','school')]):
            pair(x,107+i*26,end,k,PROFILE[v],15.5)
        for i,t in enumerate(PROFILE['focus'].split(' · ')):
            label(x,196+i*23,t,'val',16)
        pair(20,271,end,'Stack',PROFILE['stack'],15.5)
    else:
        portrait(17,48,372,438)
        line(404,49,404,H-49)
        x=422
        edge=who(x,65,15)
        line(edge+12,61,end,61)
        for i,(k,v) in enumerate([('Name','name'),('Role','role'),('School','school'),('Focus','focus'),('Stack','stack')]):
            pair(x,92+i*22,end,k,PROFILE[v])

    x=20 if compact else 422
    mid=(x+end)/2
    y=307 if compact else 211
    section(x,y,'Upstream PRs')
    for offset,k,v,k2,v2 in [(26,'Merged',N,'Repositories',len(REPOS)),(50,'Last 7 days',recent(7),'Last 30 days',recent(30))]:
        pair(x,y+offset,mid-17,k,v)
        pair(mid+17,y+offset,end,k2,v2)
        line(mid,y+offset-12,mid,y+offset+2)
    tx=x+130
    length=end-tx
    label(x,y+88,'Daily (6 wk)','key',15.5 if compact else 14)
    days=[DATES[TODAY-timedelta(days=i)] for i in range(41,-1,-1)]
    peak=max(max(days),1)
    pitch=length/42
    for i,count in enumerate(days):
        height=2.3 if count==0 else 21*count/peak
        color='edge' if count==0 else ('blue' if count>1 else 'green')
        put(f'<g><title>{TODAY-timedelta(days=41-i)} · {count} merged</title>')
        box(tx+i*pitch+1,y+91-height,pitch-2.6,height,color,1.15)
        put('</g>')
    label(x,y+119,'By repo','key',15.5 if compact else 14)
    put(f'<clipPath id="mix"><rect x="{tx}" y="{y+111}" width="{length}" height="8" rx="4"/></clipPath><g clip-path="url(#mix)">')
    running=tx
    for name,q,color in SEGMENTS:
        box(running,y+111,length*q/N,8,color)
        running+=length*q/N
    put('</g>')
    for i,(name,q,color) in enumerate(SEGMENTS):
        pos=x+4+[0,.288,.545,.797][i]*(end-x)
        dot(pos,y+139,3.8,color)
        label(pos+9,y+143,name+' '+str(q),'muted',13 if compact else 12.5)
    y=490 if compact else 388
    section(x,y,'Links & contact')
    for i,(key,value) in enumerate([('GitHub','github.com/'+PROFILE['user']),('WeChat',PROFILE['wechat']),('Projects',PROFILE['projects']),('Open to',PROFILE['available'])]):
        if value:
            pair(x,y+26+i*(26 if compact else 22),end,key,value)
    put('</svg>')
    fname=('compact' if compact else 'terminal')+'-'+theme+'.svg'
    (ASSETS/fname).write_text('\n'.join(svg)+'\n',encoding='utf-8')

for theme in ['dark','light']:
    render(theme)
    render(theme, True)
