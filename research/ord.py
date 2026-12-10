import re,sys
# usage: ord.py file V P  -> ordinal of first PageV{V}P{P} among distinct markers
f,v,p=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
seen=[];s=set()
for m in re.finditer(r'PageV(\d+)P(\d+)',open(f,encoding='utf-8',errors='replace').read()):
    k=(int(m[1]),int(m[2]))
    if k not in s: s.add(k);seen.append(k)
print(seen.index((v,p))+1 if (v,p) in s else 'missing')
