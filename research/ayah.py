import json,sys
d=json.load(open('/home/user/quran-json/data/tanzil/uthmani.json'))
for k in sys.argv[1:]:
    s,v=k.split(':'); x=d[s]
    a=x[int(v)-1] if isinstance(x,list) else x[v]
    print(k, a if isinstance(a,str) else json.dumps(a,ensure_ascii=False))
