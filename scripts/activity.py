"""Refresh the public repository and follower counts without reading private data."""
from pathlib import Path
from urllib.request import Request, urlopen
import json
user='ablanchard-dev'
def update(text,data):
    if data['login']!=user: raise ValueError('Unexpected account')
    counts=[data[k] for k in ('public_repos','followers')]
    if not all(type(n) is int and n>=0 for n in counts): raise ValueError('Invalid count')
    a,b='<!-- activity -->','<!-- /activity -->'
    if text.count(a)!=1 or text.count(b)!=1: raise ValueError('Check README markers')
    before,rest=text.split(a)
    _,after=rest.split(b)
    r,f=counts
    label=f"{r} public {'repository' if r==1 else 'repositories'} · {f} follower{'s' if f!=1 else ''}"
    return before+a+f'<a href="https://github.com/{user}?tab=repositories">{label}</a>'+b+after
if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'README.md'
    req=Request(f'https://api.github.com/users/{user}',headers={'User-Agent':'profile-refresh'})
    with urlopen(req, timeout=15) as response:
        data=json.load(response)
    path.write_text(update(path.read_text(encoding='utf-8'),data),encoding='utf-8')
