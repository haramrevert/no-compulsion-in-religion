#!/usr/bin/env python3
# Fill {{Q:key}} placeholders in a template with exact q.py cut output.
# usage: fill.py cuts.tsv template.md out.md   (run from the OpenITI root)
# cuts.tsv: key<TAB>file<TAB>start<TAB>end[<TAB>n]
import sys, subprocess, re, shlex, os
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'q.py')
cuts = {}
for line in open(sys.argv[1], encoding='utf-8'):
    if not line.strip() or line.startswith('#'): continue
    k, f, a, b, *n = line.rstrip('\n').split('\t')
    cmd = ['cut', f, a, b] + (['-n', n[0]] if n else [])
    out = subprocess.run([sys.executable, '-I', Q] + cmd, capture_output=True, text=True).stdout
    if 'TEXT:' not in out: sys.exit(f'FAILED {k}: {out[:200]}')
    pages = out.split('\n', 1)[0].replace('PAGES ', '')
    txt = out.split('TEXT:\n', 1)[1].strip()
    shown = ' '.join(shlex.quote(x) for x in cmd)
    cuts[k] = (txt, pages, shown)
t = open(sys.argv[2], encoding='utf-8').read()
import json
QURAN = json.load(open(os.environ.get('QURAN_JSON', '/home/user/quran-json/data/tanzil/uthmani.json'), encoding='utf-8'))
def ayah(m):
    s, v = m.group(1), m.group(2)
    x = QURAN[s]; a = x[int(v)-1] if isinstance(x, list) else x[v]
    a = a['text'] if isinstance(a, dict) else a
    return f'<div dir="rtl" lang="ar">\n\n> {a} ([{s}:{v}](https://quran.com/{s}/{v}))\n\n</div>'
def rep(m):
    k = m.group(1); txt, pages, shown = cuts[k]
    for ph in (m.group(2) or '').split('|')[1:]:
        if ph not in txt: sys.exit(f'bold phrase not in {k}: {ph}')
        txt = txt.replace(ph, f'**{ph}**', 1)
    return f'<div dir="rtl" lang="ar">\n\n> {txt}\n\n</div>\n\n<!-- `q.py {shown}` (OpenITI pages {pages}) -->'
t = re.sub(r'\{\{A:(\d+):(\d+)\}\}', ayah, t)
t2 = re.sub(r'\{\{Q:([\w-]+)((?:\|[^}|]+)*)\}\}', rep, t)
missing = re.findall(r'\{\{[QA]:.{0,60}', t2)
if missing: sys.exit(f'unfilled {missing}')
open(sys.argv[3], 'w', encoding='utf-8').write(t2)
print('filled', len(cuts))
