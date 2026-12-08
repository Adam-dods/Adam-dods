"""Refresh the OXIDUS Pixel Studio panels from GitHub."""
import base64
import datetime as dt
import json
import os
import re
import textwrap
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
LOGIN = "Adam-dods"
REPO = "axios-windows-investigation"
BG, BORDER, GREEN, MUTED, WHITE = "#121b25", "#293a49", "#80e6aa", "#8fa5b7", "#e7eff6"

def t(x,y,s,size=16,color=WHITE,weight="normal",anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'

def r(x,y,w,h,fill,rx=0,stroke=None):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"' + (f' stroke="{stroke}"' if stroke else '') + '/>'

def svg(h,parts,label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="920" height="{h}" viewBox="0 0 920 {h}" role="img"><title>{escape(label)}</title>'+''.join(parts)+'</svg>\n'

def box(h):
    return [r(1,1,918,h-2,BG,12,BORDER)]

def short(s,n):
    return s if len(s)<=n else s[:n-1]+'…'

def studio(d):
    original=(ROOT/'assets/studio.svg').read_text(encoding='utf-8')
    commits=d['commits'] or [('—','No public commits returned')]
    step=17
    length=len(commits)*step
    p=['<g>']
    for j in range(max(2,(110+length-1)//length+1)):
        for i,(sha,msg) in enumerate(commits):
            p.append(t(230,166+(j*len(commits)+i)*step,f'{sha}  {short(msg,34)}',11,GREEN if i%2==0 else '#b0c8ba'))
    p += [f'<animateTransform attributeName="transform" type="translate" from="0 0" to="0 -{length}" dur="{max(10,len(commits)*3)}s" repeatCount="indefinite"/>','</g>']
    result,n=re.subn(r'(?s)(<!-- COMMITS START -->).*?(<!-- COMMITS END -->)',lambda m:m.group(1)+''.join(p)+m.group(2),original)
    if n!=1:
        raise RuntimeError('Studio commit markers missing or duplicated')
    return result

def about(d):
    p=box(140)+[t(25,29,'> ABOUT',15,GREEN),t(25,64,short(d['name'],38),26,WHITE,'bold'),t(25,88,'Cybersecurity Researcher | Vulnerability Research & Threat Intelligence',14,WHITE),t(25,111,f"{d['followers']} followers  /  {d['repos']} public repositories  /  {d['stars']} stars",13,MUTED),r(803,22,94,94,'#233746',8,BORDER)]
    if d.get('avatar'):
        p += [f'<image x="809" y="28" width="82" height="82" xlink:href="{d["avatar"]}"/>']
    else:
        p += [t(850,82,'OX',28,GREEN,'bold','middle')]
    return svg(140,p,'About '+d['name'])

def stats(d):
    p=box(87)
    for i,(label,value) in enumerate([('COMMITS',d['commit_count']),('PULL REQUESTS',d['prs']),('STARS',d['stars']),('BEST STREAK',f"{d['best']}d")]):
        x=25+230*i
        p += [t(x,40,value,30,WHITE,'bold'),t(x,65,label,13,MUTED)]
    return svg(87,p,'GitHub statistics: past 12 months; stars across public repositories')

def project(d):
    p=[t(4,23,'> PROJECTS',19,GREEN,'bold'),r(1,40,918,115,BG,12,BORDER),r(18,58,78,78,'#48352c',8),'<path d="M30 73h54v11H30zM30 95h54v11H30zM51 60h12v67H51z" fill="#b77c56"/>',r(42,85,30,12,'#e0b58d'),t(57,95,'A',11,'#36261f','bold','middle'),t(115,76,REPO,20,WHITE,'bold')]
    for i,line in enumerate(textwrap.wrap(d['description'],77)[:2]):
        p.append(t(115,101+i*18,line,14,MUTED))
    p += [t(893,138,f"★ {d['repo_stars']}   ● {d['language']}",14,GREEN,'normal','end')]
    return svg(157,p,'AXIOS project card')

def format_days(n):
    return f"{n} day" if n == 1 else f"{n} days"

def activity(d):
    p=box(206)+[t(25,29,'> ACTIVITY',16,GREEN),t(25,48,'LAST 26 WEEKS',11,MUTED)]
    palette=['#25333f','#164934','#22744b','#38a96a','#86e8a8']
    for x,week in enumerate(d['weeks'][-26:]):
        for day in week:
            n=day['contributionCount']
            lvl=0 if n==0 else 1 if n<=2 else 2 if n<=5 else 3 if n<=9 else 4
            p.append(r(25+x*21,62+day['weekday']*17,17,13,palette[lvl],2))
    for i,(label,value) in enumerate([('CURRENT STREAK',format_days(d['current'])),('BEST STREAK',format_days(d['best'])),('PAST 12 MONTHS',d['total'])]):
        y=57+i*47
        p += [t(615,y,label,12,MUTED),t(615,y+22,value,22,WHITE,'bold')]
    p += [t(25,190,'GitHub contribution calendar / UTC / trailing 12 months',12,MUTED)]
    return svg(206,p,'GitHub contribution activity')

def request(url,body=None,token=None,limit=4000000):
    headers={'User-Agent':'oxidus-profile','Accept':'application/vnd.github+json'}
    if token:
        headers['Authorization']='Bearer '+token
    if body is not None:
        headers['Content-Type']='application/json'
    with urlopen(Request(url,data=json.dumps(body).encode() if body is not None else None,headers=headers),timeout=30) as f:
        data=f.read(limit+1)
        if len(data)>limit:
            raise ValueError('Response exceeds limit')
        return data

def live():
    token=os.environ['GH_TOKEN']
    query="""query($login:String!,$after:String){user(login:$login){login name avatarUrl followers{totalCount} repositories(first:100,after:$after,privacy:PUBLIC,ownerAffiliations:[OWNER]){totalCount nodes{stargazerCount} pageInfo{hasNextPage endCursor}} contributionsCollection{totalCommitContributions totalPullRequestContributions contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}} repository(name:"axios-windows-investigation"){description stargazerCount primaryLanguage{name}}}}"""
    after=None
    stars=0
    u=None
    while True:
        data=json.loads(request('https://api.github.com/graphql',{'query':query,'variables':{'login':LOGIN,'after':after}},token))
        if data.get('errors') or not data.get('data',{}).get('user'):
            raise RuntimeError('GitHub GraphQL returned errors: '+str(data.get('errors')))
        row=data['data']['user']
        u=u or row
        repos=row['repositories']
        stars+=sum(i['stargazerCount'] for i in repos['nodes'])
        page=repos['pageInfo']
        if not page['hasNextPage']:
            break
        after=page['endCursor']
    col=u['contributionsCollection']
    cal=col['contributionCalendar']
    weeks=[w['contributionDays'] for w in cal['weeks']]
    days=[day for week in weeks for day in week]
    best=run=0
    prev=None
    for day in days:
        date=dt.date.fromisoformat(day['date'])
        run=(run+1 if prev==date-dt.timedelta(days=1) else 1) if day['contributionCount'] else 0
        best=max(best,run)
        prev=date
    today=dt.datetime.now(dt.timezone.utc).date()
    active={dt.date.fromisoformat(day['date']) for day in days if day['contributionCount']}
    end=today if today in active else today-dt.timedelta(days=1)
    current=0
    while end in active:
        current+=1
        end-=dt.timedelta(days=1)
    commits=json.loads(request(f'https://api.github.com/repos/{LOGIN}/{REPO}/commits?author={LOGIN}&per_page=8',token=token))
    repo=u['repository']
    avatar=None
    try:
        a=u['avatarUrl']
        parsed=urlparse(a)
        if parsed.scheme=='https' and parsed.hostname=='avatars.githubusercontent.com':
            raw=request(a,limit=1000000)
            mime='image/png' if raw.startswith(b'\x89PNG') else 'image/jpeg' if raw.startswith(b'\xff\xd8') else 'image/gif' if raw.startswith(b'GIF8') else None
            if mime:
                avatar='data:'+mime+';base64,'+base64.b64encode(raw).decode()
    except Exception:
        pass
    return dict(name=u['name'] or u['login'],followers=u['followers']['totalCount'],repos=u['repositories']['totalCount'],stars=stars,commit_count=col['totalCommitContributions'],prs=col['totalPullRequestContributions'],best=best,current=current,total=cal['totalContributions'],weeks=weeks,description=repo['description'] or '',repo_stars=repo['stargazerCount'],language=(repo['primaryLanguage'] or {}).get('name','—'),commits=[(c['sha'][:7],(c['commit']['message'].splitlines() or [''])[0]) for c in commits],avatar=avatar)

def main():
    d=live()
    outputs={name:fn(d) for name,fn in [('studio',studio),('about',about),('stats',stats),('project',project),('activity',activity)]}
    from xml.etree import ElementTree
    for content in outputs.values():
        ElementTree.fromstring(content)
    for name,content in outputs.items():
        (ROOT/'assets'/f'{name}.svg').write_text(content,encoding='utf-8')

if __name__=='__main__':
    main()
