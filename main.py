"""Resolve structured document anchor references and report missing targets, duplicate anchors and self-links."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def ident(s):
    require(isinstance(s,str) and 0 < len(s) <= 128 and bool(re.fullmatch(r'[A-Za-z0-9_.:-]+',s)), 'invalid identifier')
    return s


def integer(n,low=0,high=10**9):
    require(type(n) is int and low<=n<=high, 'invalid integer')
    return n


def number(n,low=-10**9,high=10**9):
    require(type(n) in (float,int) and low<=n<=high, 'invalid number')
    return n


def rows(x,limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x

def analyze(p):
    fields(p,'sections')
    graph={}
    for s in rows(p['sections']):
        fields(s,'id references'); k=ident(s['id']); require(k not in graph,'duplicate anchor')
        graph[k]=[ident(v) for v in rows(s['references'],1000)]
    resolved=0; missing=[]; self_links=[]; incoming=Counter()
    for a,targets in graph.items():
        for b in targets:
            if b not in graph: missing.append([a,b])
            else:
                resolved+=1; incoming[b]+=1
                if a==b: self_links.append(a)
    return {'anchors':len(graph),'resolved':resolved,'missing':missing,'self_links':self_links,'unreferenced':sorted(set(graph)-set(incoming))}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(json.loads(data)),indent=2,allow_nan=False))
    except (OSError,ValueError,TypeError,KeyError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
