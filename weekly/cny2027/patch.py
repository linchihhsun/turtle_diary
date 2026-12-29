import sys,json
src,dst=sys.argv[1:3];s=open(src).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("n<Date.UTC(2026,11,31,16,0)}","n<Date.UTC(2026,11,29,4,0)}\nfunction cnyWindow(){const n=Date.now();return !xmasWindow()&&n>=Date.UTC(2026,11,29,4,0)&&n<Date.UTC(2027,1,20,16,0)} // until the end of the Lantern Festival, 2027-02-20 (Taiwan time)")
rep("return/[?&]xmas=[01]/.test(location.href)","return/[?&](xmas|cny)=[01]/.test(location.href)")
rep("return xmasWindow()})();","return xmasWindow()})();\nconst CNY=(()=>{if(XMAS)return false;try{const h=location.href;if(/[?&]cny=0/.test(h))return false;if(/[?&]cny=1/.test(h))return true}catch(e){}return cnyWindow()})();")
rep("if(XMAS_FORCED||xmasWindow()===XMAS)return;","if(XMAS_FORCED||(xmasWindow()===XMAS&&cnyWindow()===CNY))return;")
rep("const fairyCols=XMAS?[0xffb45a,0xffa84a,0xffbe6a,0xffb45a,0xffa84a]:","const fairyCols=XMAS?[0xffb45a,0xffa84a,0xffbe6a,0xffb45a,0xffa84a]:CNY?[0xff4a36,0xffc447,0xff4a36,0xff7a3c,0xffc447]:")
rep("const FN=XMAS?84:40,FX0=XMAS?-13.9:-6.6,FW=XMAS?27.8:13.2;","const FN=XMAS||CNY?84:40,FX0=XMAS||CNY?-13.9:-6.6,FW=XMAS||CNY?27.8:13.2;")
rep("plantBig=XMAS?xmasTree():potPlant(1.1);plantBig.position.set(XMAS?5.15:5.0,FLOORY,1.3);","plantBig=XMAS?xmasTree():CNY?cnyTree():potPlant(1.1);plantBig.position.set(XMAS||CNY?5.15:5.0,FLOORY,1.3);if(CNY)plantBig.scale.setScalar(1.12);")
rep("if(XMAS)addXmas()}","if(XMAS)addXmas();if(CNY)addCny()}")
rep("  if(XMAS)xmasOutside(G);\n","  if(XMAS)xmasOutside(G);if(CNY)cnyOutside(G);\n")
rep('XMAS_T[ROOM_THEMES[id]?id:"girl"]):T0,WP=','XMAS_T[ROOM_THEMES[id]?id:"girl"]):CNY?Object.assign({},T0,CNY_T[ROOM_THEMES[id]?id:"girl"]):T0,WP=')
rep("RT.wire.visible=T.fairy||XMAS;fairy.forEach(b=>b.visible=T.fairy||XMAS);","RT.wire.visible=T.fairy||XMAS||CNY;fairy.forEach(b=>b.visible=T.fairy||XMAS||CNY);")
rep("  if(XMAS)xmasTick(","  if(CNY)cnyTick(tw2,dt,wet||cond===\"fog\",night,lampK);\n  if(XMAS)xmasTick(")
rep("addPlants();\nconst WXI=",open('weekly/cny2027/cny.js').read()+"addPlants();\nconst WXI=")
rep("function scheduleMusic(style){\n  if(XMAS)return scheduleXmas(style);",open('weekly/cny2027/music.js').read()+"function scheduleMusic(style){\n  if(XMAS)return scheduleXmas(style);\n  if(CNY)return scheduleCny(style);")
NEWS='''NEWS.push({id:"news-cny-2027",when(){return CNY},show(){
  const im=cnyNewsImg();
  const v=openDialog('<div class="nrwrap" style="background:linear-gradient(180deg,#ffd9b8,#fff3dc)"><div style="height:190px;overflow:hidden;display:flex;align-items:center;justify-content:center">'+(im?'<img src="'+im+'" alt="" style="height:300px;width:300px;max-width:none;flex:none">':"")+'</div></div><h3>'+Z("羊年快樂！")+"</h3><p>"+Z("聖誕節過完了，"+S.name+"的房間換上新年布置！有紅燈籠、春聯和金桔樹，窗外還來了三隻小羊。")+"</p><p>"+Z("天黑之後，記得看看窗外喔！")+'</p><div style="display:flex;justify-content:center"><button class="ybtn" id="newsGo">'+Z("新年快樂")+"</button></div>");
  v.querySelector("#newsGo").onclick=()=>{newsMark(this.id,true);closeSheet()}}});

'''
rep("/* ================= Main loop ================= */",NEWS+"/* ================= Main loop ================= */")
ZY=json.load(open('weekly/cny2027/zy.json'))
if ZY: rep('const ZY = {','const ZY = {'+"".join('%s: %s, '%(json.dumps(k,ensure_ascii=False),json.dumps(v,ensure_ascii=False)) for k,v in ZY.items()))
open(dst,'w').write(s);print('ok',len(s))
