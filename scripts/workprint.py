"""Render a deterministic visual archive of public default-branch revisions."""
import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/workprint'
OWNER = 'saaedimam'
PROJECTS = {
    'the-abusement-park': ('Abusement Park', 'Matchday analytics'),
    'fpl-skill': ('FPL Skill', 'Decision intelligence'),
    'BraviaHud': ('BraviaHUD', 'Device integration'),
    'luckystorePOS': ('LuckyStorePOS', 'Retail software'),
}
LIMIT = 12
THEMES = {
    'dark': ('#10191B', '#F1F5ED', '#A9B9B4', '#344744', '#A8E8B1', '#203330'),
    'light': ('#F4F5EF', '#182724', '#4F625B', '#C6D0C5', '#23663D', '#E0E8DB'),
}

def validate(data):
    observed = datetime.strptime(data['observed_utc'], '%Y-%m-%d').date()
    if set(data['repositories']) != set(PROJECTS):
        raise ValueError('Unexpected repository set')
    for rows in data['repositories'].values():
        if not 1 <= len(rows) <= LIMIT or len({r[0] for r in rows}) != len(rows):
            raise ValueError('Invalid revision count or duplicate')
        for sha, date in rows:
            if not re.fullmatch(r'[0-9a-f]{40}', sha):
                raise ValueError('Invalid revision SHA')
            stamp = datetime.strptime(date, '%Y-%m-%dT%H:%M:%SZ')
            if stamp.date() > observed:
                raise ValueError('Revision date exceeds observation date')
    return data

def get_json(path):
    req = Request('https://api.github.com' + path, headers={
        'Accept': 'application/vnd.github+json', 'User-Agent': 'saaedimam-workprint',
        'X-GitHub-Api-Version': '2022-11-28',
    })
    with urlopen(req, timeout=20) as response:
        return json.load(response)

def refresh(previous):
    rows = {}
    for repo in PROJECTS:
        path = f'/repos/{OWNER}/{repo}'
        metadata = get_json(path)
        if metadata.get('private') is not False or metadata.get('visibility') != 'public' or metadata.get('full_name','').lower() != f'{OWNER}/{repo}'.lower():
            raise ValueError('Public repository identity could not be verified')
        commits = get_json(path + f'/commits?per_page={LIMIT}')
        rows[repo] = [[c['sha'], c['commit']['committer']['date']] for c in commits]
    if rows == previous['repositories']:
        return previous
    return validate({'observed_utc': datetime.now(timezone.utc).date().isoformat(), 'repositories': rows})

def fingerprint(sha):
    bits = f'{int(sha[:7],16):028b}'[:25]
    return [(i % 5, i // 5) for i, bit in enumerate(bits) if bit == '1']

def render(data, theme):
    bg, ink, muted, line, accent, tile = THEMES[theme]
    W,H=640,480
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
             '<title id="title">Workprint — Saaed Imam</title>',
             '<desc id="desc">Four selected public repositories, with up to twelve default-branch commit fingerprints per repository, oldest to newest. Each fingerprint is the first 25 bits of its commit SHA. Latest revision dates and hashes are shown.</desc>',
             f'<rect width="{W}" height="{H}" rx="12" fill="{bg}"/>',
             f'<g fill="{ink}" font-family="Arial, Helvetica, sans-serif">']
    def text(x,y,s,size=20,fill=ink,weight=400,anchor='start',font=None):
        style = f' font-family="{font}"' if font else ''
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{style}>{escape(str(s))}</text>')
    def rule(y): parts.append(f'<path d="M28 {y}H612" stroke="{line}"/>')
    text(28,35,'WORKPRINT / REVISION INDEX',16,muted,700)
    text(612,35,data['observed_utc']+' UTC',14,muted,400,'end','monospace')
    text(26,90,'Saaed Imam',50,ink,700)
    total=sum(map(len,data['repositories'].values()))
    text(28,119,f'{total} sampled revisions · 4 public repositories',18,muted)
    rule(136)
    for index,(repo,(label,domain)) in enumerate(PROJECTS.items()):
        commits=data['repositories'][repo]; y=148+index*68
        text(28,y+23,label,23,ink,700)
        text(28,y+45,commits[0][1][:10]+'  /  '+commits[0][0][:7],15,muted,400,font='monospace')
        for j,(sha,_) in enumerate(reversed(commits)):
            x=300+(12-len(commits)+j)*26; top=y+13
            latest=j==len(commits)-1
            parts.append(f'<rect x="{x}" y="{top}" width="22" height="22" rx="3" fill="{tile}" stroke="{accent if latest else line}" stroke-width="{1.4 if latest else .6}"/>')
            path = ''.join(f'M{x+2+xx*3.6:.1f} {top+2+yy*3.6:.1f}h2.9v2.9h-2.9z' for xx,yy in fingerprint(sha))
            if path: parts.append(f'<path d="{path}" fill="{accent if latest else muted}"/>')
        rule(y+59)
    text(28,440,'One mark = one Git revision',16,muted)
    text(612,440,'OLDEST → LATEST',15,muted,700,'end')
    text(28,463,'Snapshot / public default branches',15,muted)
    text(612,463,'SHA-derived · not a score',15,muted,400,'end')
    parts.extend(['</g>','</svg>'])
    svg='\n'.join(parts)+'\n'; ET.fromstring(svg)
    return svg

def evidence(data):
    return '\n'.join(['# Workprint revision evidence','',f"Snapshot recorded: {data['observed_utc']} UTC.",'',
        'Up to 12 returned default-branch revisions per selected public repository. Each mark encodes the first 25 SHA bits; order is oldest to latest, not a time axis. Not a measure of productivity, code quality or deployment health.','',
        *[f"- [{PROJECTS[repo][0]}](https://github.com/{OWNER}/{repo}) — {len(rows)} sampled; latest listed revision [{rows[0][0][:7]}](https://github.com/{OWNER}/{repo}/commit/{rows[0][0]}) on {rows[0][1][:10]} UTC." for repo,rows in data['repositories'].items()],
        '', 'Full sampled SHA and date records: [revisions.json](revisions.json).'])+'\n'

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--refresh',action='store_true'); args=parser.parse_args()
    old=validate(json.loads((OUT/'revisions.json').read_text()))
    data=refresh(old) if args.refresh else old
    outputs={OUT/'revisions.json':json.dumps(data,indent=2)+'\n', OUT/'EVIDENCE.md':evidence(data)}
    for theme in THEMES: outputs[OUT/f'{theme}.svg']=render(data,theme)
    for path,content in outputs.items():
        if not path.exists() or path.read_text()!=content:
            temp=path.with_suffix(path.suffix+'.tmp'); temp.write_text(content); temp.replace(path)

if __name__=='__main__': main()
