#!/usr/bin/env python3
# q.py find "<phrase>" <path>.. [-c N] [-m N] | cut <file> "<start>" "<end>" [-n K] | meta <file> | verify <report.md>
import re, sys, os, argparse, shlex, subprocess
D = re.compile(r'[ً-ْٰـۖ-ۭ]')
M = re.compile(r'PageV\d+P\d+|ms\d+|~~|^#+ ?|\|+|[-]|@Q[BE]@|«\d+»|\[ص: \d+\]|(?<=[ء-ي])\d{1,2}(?=[\s،؛.:,])', re.M)
P = re.compile(r'PageV(\d+)P(\d+)')
T = str.maketrans('أإآٱىة', 'اااايه')
def nq(s): return re.sub(r'\s+', ' ', D.sub('', s).translate(T)).strip()
def clean(s): return re.sub(r'\s+', ' ', M.sub(' ', s)).strip()
def build(t):
    skip = bytearray(len(t))
    for m in M.finditer(t): skip[m.start():m.end()] = b'\1' * (m.end() - m.start())
    o, ix, sp = [], [], True
    for i, c in enumerate(t):
        if skip[i] or c.isspace():
            if not sp: o.append(' '); ix.append(i); sp = True
        elif not D.match(c): o.append(c.translate(T)); ix.append(i); sp = False
    return ''.join(o), ix
def page(t, pos):  # a marker closes its page: the next marker after a match is its page
    m = P.search(t, pos); return '%d/%d' % (int(m[1]), int(m[2])) if m else '?'
def files(ps):
    for p in ps:
        if os.path.isfile(p): yield p; continue
        for d, _, fs in os.walk(p):
            for f in sorted(fs):
                if '-ara' in f and not f.endswith(('.yml', '.md')): yield os.path.join(d, f)
def find(a):
    q, n = nq(a.phrase), 0
    for f in files(a.paths):
        t = open(f, encoding='utf-8', errors='replace').read(); s, ix = build(t); i = s.find(q)
        while i >= 0 and n < a.m:
            lo, hi = ix[max(0, i - a.c)], ix[min(len(ix) - 1, i + len(q) + a.c)]
            print(f'FILE {f}\nPAGE {page(t, ix[i])}\n{clean(t[lo:hi])}\n'); n += 1; i = s.find(q, i + len(q))
    print(f'[{n} hit(s)]')
def cut(a):
    t = open(a.file, encoding='utf-8', errors='replace').read(); s, ix = build(t); pos = -1
    for _ in range(a.n):
        pos = s.find(nq(a.start), pos + 1)
        if pos < 0: sys.exit('START NOT FOUND')
    e = nq(a.end); j = s.find(e, pos)
    if j < 0: sys.exit('END NOT FOUND')
    o1, o2 = ix[pos], ix[min(j + len(e) - 1, len(ix) - 1)] + 1
    while o2 < len(t) and D.match(t[o2]): o2 += 1
    a_, b_ = page(t, o1), page(t, o2 - 1)
    print(f"PAGES {a_ if a_ == b_ else a_ + ' to ' + b_}\nTEXT:\n{clean(t[o1:o2])}")
def meta(a):
    for l in open(a.file, encoding='utf-8', errors='replace'):
        if not l.startswith('#META#'):
            if l.strip() and not l.startswith('######'): break
        elif not re.search('NODATA|NOTGIVEN|NOCODE', l): print(l.rstrip()[:200])
def verify(a):  # re-run every `q.py cut ...` in a report; its output must be in the report
    r = open(a.file, encoding='utf-8').read(); nr = nq(r.replace('*', '')); bad = 0
    cmds = dict.fromkeys(re.findall(r'`q\.py (cut [^`]+)`', r))
    for c in cmds:
        out = subprocess.run([sys.executable, __file__] + shlex.split(c), capture_output=True, text=True).stdout
        x = nq(out.split('TEXT:', 1)[-1]) if 'TEXT:' in out else ''
        if not x or not (x in nr or (x[:60] in nr and x[-60:] in nr)): bad += 1; print('FAIL', c[:150])
    print(f'{len(cmds) - bad}/{len(cmds)} verified')
p = argparse.ArgumentParser(); sp = p.add_subparsers(dest='cmd', required=True)
x = sp.add_parser('find'); x.add_argument('phrase'); x.add_argument('paths', nargs='+'); x.add_argument('-c', type=int, default=120); x.add_argument('-m', type=int, default=5)
x = sp.add_parser('cut'); x.add_argument('file'); x.add_argument('start'); x.add_argument('end'); x.add_argument('-n', type=int, default=1)
x = sp.add_parser('meta'); x.add_argument('file'); x = sp.add_parser('verify'); x.add_argument('file')
a = p.parse_args(); {'find': find, 'cut': cut, 'meta': meta, 'verify': verify}[a.cmd](a)
