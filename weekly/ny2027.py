import sys,json,re
src,dst=sys.argv[1:3];s=open(src).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rep("/* ================= Main loop ================= */",open('weekly/ny2027.js').read()+"/* ================= Main loop ================= */")
# draw the 3D room only now and then while the greeting covers it, so the fireworks stay smooth
rep('  renderer.render(scene,camera);\n}\n','  if(!NY27.el||(NY27.f=(NY27.f||0)+1)%10===0)renderer.render(scene,camera);\n}\n')
i=s.rfind('</style>',0,s.find('<script>',5000000));s=s[:i]+open('weekly/ny2027.css').read()+s[i:]
m=s.find('const ZY = ')+11;ZY,_=json.JSONDecoder().raw_decode(s[m:])
add={"煙火":"ㄧㄢ ㄏㄨㄛˇ","煙":"ㄧㄢ","點一點":"ㄉㄧㄢˇ ㄧˋ ㄉㄧㄢˇ","天空":"ㄊㄧㄢ ㄎㄨㄥ","就能放":"ㄐㄧㄡˋ ㄋㄥˊ ㄈㄤˋ","新的一年":"ㄒㄧㄣ ˙ㄉㄜ ㄧˋ ㄋㄧㄢˊ"}
for t in ["新年快樂","祝你","年平安健康","天天開心","點一點天空","就能放煙火喔","開始新的一年"]:
    k=0;o=[]
    while k<len(t):
        for L in range(min(16,len(t)-k),0,-1):
            w=t[k:k+L]
            if w in ZY or w in add:o.append(w+"="+(ZY.get(w) or add[w]));k+=L;break
        else:raise SystemExit("missing "+t[k])
    print(o)
new={k:v for k,v in add.items() if k not in ZY}
s=s[:m]+'{'+"".join('%s: %s, '%(json.dumps(k,ensure_ascii=False),json.dumps(v,ensure_ascii=False)) for k,v in new.items())+s[m+1:]
open(dst,'w').write(s);print('ok',len(s))
