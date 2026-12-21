# -*- coding: utf-8 -*-
"""Weekly shop items 2026-12-21 (冬天暖呼呼).
Usage: python3 weekly/2026-12-21.py index.html beta.html
Reads the first file, applies exact string replacements (each must occur exactly once), writes the second.
Adds: wallpaper mechanism (kind:"wallpaper", WALLPAPERS, S.wallpaper) + 雪花壁紙, 小烏龜時鐘 (room deco),
冰屋小企鵝 (tank deco), 南瓜 (food), and a weekly announcement.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:120])
    s = s.replace(old, new)


# ---------- 1. wallpaper data (before the room themes so it exists before any applyRoomTheme call) ----------
rep('/* ================= Room themes: 小女孩 / 小男孩 / 大人（女） / 大人（男） ================= */\nconst ROOM_THEMES={',
    '''/* ================= Shop wallpapers (kind:"wallpaper"): override only the wall fields of the room theme ================= */
var WALLPAPERS={
  wk1221_snow:{wall:"#d8eaf6",stripe:"rgba(255,255,255,.3)",pat:"snow",patC:"#ffffff",dotC:"rgba(0,0,0,0)",dot2:"#bcd9ee",tw:"#f4f8fb"}
};
function wpCur(){try{return S&&S.wallpaper&&WALLPAPERS[S.wallpaper]?S.wallpaper:""}catch(e){return""}}
var wpThumbs={};
function wpThumb(id,size){const key=id+"@"+size;if(wpThumbs[key])return wpThumbs[key];
  try{const T=Object.assign({},ROOM_THEMES.girl,WALLPAPERS[id]),tile=roomTex(T).wall.image;
    const c=document.createElement("canvas");c.width=c.height=size;const x=c.getContext("2d"),k=size/200,r=22*k;
    x.beginPath();x.moveTo(r,0);x.arcTo(size,0,size,size,r);x.arcTo(size,size,0,size,r);x.arcTo(0,size,0,0,r);x.arcTo(0,0,size,0,r);x.closePath();x.clip();
    const p=x.createPattern(tile,"repeat");x.save();x.scale(.62*k,.62*k);x.fillStyle=p;x.fillRect(0,0,size/(.62*k),size/(.62*k));x.restore();
    const wy=size*.74;x.fillStyle=T.tw||"#f3f6f8";x.fillRect(0,wy,size,size*.16);x.fillStyle="rgba(0,0,0,.08)";x.fillRect(0,wy,size,3*k);
    x.fillStyle="#ffffff";x.fillRect(0,wy-5*k,size,6*k);
    x.fillStyle="#d8a873";x.fillRect(0,size*.9,size,size*.1);x.fillStyle="rgba(120,80,40,.25)";x.fillRect(0,size*.9,size,2*k);
    x.strokeStyle="rgba(0,0,0,.12)";x.lineWidth=4*k;x.stroke();
    wpThumbs[key]=c.toDataURL("image/png")}catch(e){wpThumbs[key]=""}
  return wpThumbs[key]}

/* ================= Room themes: 小女孩 / 小男孩 / 大人（女） / 大人（男） ================= */
const ROOM_THEMES={''')

# ---------- 2. new wall pattern: snowflakes ----------
rep('''    if(T.pat!=="none"){x.fillStyle=T.dotC;for(const [a,b] of [[192,64],[64,192]])if(T.pat!=="star")''',
    '''    if(T.pat==="snow"){const flake=(cx,cy,r,c,lw)=>{x.save();x.translate(cx,cy);x.strokeStyle=c;x.lineWidth=lw;x.lineCap="round";for(let i=0;i<6;i++){x.rotate(Math.PI/3);x.beginPath();x.moveTo(0,0);x.lineTo(0,-r);x.moveTo(0,-r*.55);x.lineTo(-r*.3,-r*.82);x.moveTo(0,-r*.55);x.lineTo(r*.3,-r*.82);x.stroke()}x.fillStyle=c;x.beginPath();x.arc(0,0,lw*.9,0,7);x.fill();x.restore()};
      flake(64,64,17,T.patC,2.6);flake(192,192,17,T.patC,2.6);flake(192,64,8,T.patC,1.8);flake(64,192,8,T.patC,1.8)}
    if(T.pat!=="none"){x.fillStyle=T.dotC;for(const [a,b] of [[192,64],[64,192]])if(T.pat!=="star")''')

# ---------- 3. applyRoomTheme: wallpaper overrides the wall (also at Christmas); keep the photo wall when no wallpaper ----------
rep('''  const T0=ROOM_THEMES[id]||ROOM_THEMES.girl,T=XMAS?Object.assign({},T0,XMAS_T[ROOM_THEMES[id]?id:"girl"]):T0;buildThemeToys();
  const tx=roomTex(T);
  RT.wallMats.forEach(m=>{m.map=tx.wall;m.needsUpdate=true});''',
    '''  const T0=ROOM_THEMES[id]||ROOM_THEMES.girl,T1=XMAS?Object.assign({},T0,XMAS_T[ROOM_THEMES[id]?id:"girl"]):T0,WP=wpCur(),T=WP?Object.assign({},T1,WALLPAPERS[WP]):T1;buildThemeToys();RT.wp=WP;
  const tx=roomTex(T);
  RT.wallMats.forEach((m,i)=>{let t=tx.wall;if(WP&&i>0){t=tx.wall.clone();t.needsUpdate=true;t.repeat.set(30/2.2,13/2.2)}m.map=t;m.needsUpdate=true});''')
rep('''loadImg("wall_"+(ROOM_THEMES[id]?id:"girl"),im=>{if(RT.cur!==id)return;''',
    '''loadImg("wall_"+(ROOM_THEMES[id]?id:"girl"),im=>{if(RT.cur!==id||RT.wp)return;''')
rep('''if(RT.cur!==(S.room||"girl"))applyRoomTheme(S.room||"girl");''',
    '''if(RT.cur!==(S.room||"girl")||(RT.wp||"")!==wpCur())applyRoomTheme(S.room||"girl");''')

# ---------- 4. thumbnails for wallpapers; food models for weekly foods ----------
rep('''function thumb(id,size){
  if(typeof NEWM!=="undefined"&&NEWM[id]&&!NEWM[id].gen)return"models/"+id+".png";''',
    '''function thumb(id,size){
  if(typeof WALLPAPERS!=="undefined"&&WALLPAPERS[id])return wpThumb(id,size||200);
  if(typeof NEWM!=="undefined"&&NEWM[id]&&!NEWM[id].gen)return"models/"+id+".png";''')
rep('''function itemModel(id){
  {const m2=itemModel2(id);if(m2)return m2}''',
    '''function itemModel(id){
  if(typeof WK_FOODG!=="undefined"&&WK_FOODG[id])return WK_FOODG[id]();
  {const m2=itemModel2(id);if(m2)return m2}''')
rep('''const list=["pellet","veg","cabbage","carrot","duckweed","fish","worm","melon","berry","shrimp"].filter(k=>k==="pellet"||S.owned[k]);''',
    '''const wkf=typeof WK_FEED!=="undefined"?WK_FEED:[],list=["pellet","veg","cabbage","carrot","duckweed","fish","worm","melon","berry","shrimp"].concat(wkf).filter(k=>k==="pellet"||S.owned[k]);''')
rep('''(list.length<10?Z("商店可以換更多食物。"):"")''', '''(list.length<10+wkf.length?Z("商店可以換更多食物。"):"")''')

# ---------- 5. shop: wallpaper kind + 房間 tab ----------
rep('''const KIND_TXT={tank:"水缸大小",''', '''const KIND_TXT={wallpaper:"房間壁紙",tank:"水缸大小",''')
rep('''function isUsing(x){
  if(x.kind==="platform")''', '''function isUsing(x){
  if(x.kind==="wallpaper")return S.wallpaper===x.id;
  if(x.kind==="platform")''')
rep('''["life","生物"],["deco","裝飾"]];''', '''["life","生物"],["deco","裝飾"],["room","房間"]];''')
rep('''function shopCatOf(x){return x.xmas?"xmas":x.grad?"grad":''', '''function shopCatOf(x){return x.xmas?"xmas":x.grad?"grad":x.kind==="wallpaper"||x.roomDeco?"room":''')
rep('''      if(it.kind==="platform")return isUsing(it)?{label:"正在用",disabled:true}''',
    '''      if(it.kind==="wallpaper")return isUsing(it)?{label:"換回房間原本的牆",fn:()=>{S.wallpaper="";rebuildDecor();save();toast("換回來了！");openShop()}}:{label:"換上這款壁紙",fn:()=>{S.wallpaper=it.id;rebuildDecor();save();toast("換好了！");openShop()}};
      if(it.kind==="platform")return isUsing(it)?{label:"正在用",disabled:true}''')
rep('''  if(item.kind==="frame")S.deco.frame=item.id;
  if(item.kind==="deco"||item.kind==="buddy")S.deco[item.id]=true;
  if(item.kind==="tool"&&item.id==="timer"){S.lampOn=(tw(nowMs()).hf>=8&&tw(nowMs()).hf<20)}
  if(item.id==="uvblamp")S.setup.lamp="uvb";if(item.id==="tank_m")S.setup.tank="m";if(item.id==="tank_l")S.setup.tank="l";if(item.id==="filter")S.setup.filter="yes";
  rebuildDecor();toast(''',
    '''  if(item.kind==="frame")S.deco.frame=item.id;
  if(item.kind==="wallpaper")S.wallpaper=item.id;
  if(item.kind==="deco"||item.kind==="buddy")S.deco[item.id]=true;
  if(item.kind==="tool"&&item.id==="timer"){S.lampOn=(tw(nowMs()).hf>=8&&tw(nowMs()).hf<20)}
  if(item.id==="uvblamp")S.setup.lamp="uvb";if(item.id==="tank_m")S.setup.tank="m";if(item.id==="tank_l")S.setup.tank="l";if(item.id==="filter")S.setup.filter="yes";
  rebuildDecor();toast(''')
rep('''function frEquip(item){
  if(item.kind==="platform"){S.deco.platform=item.id;S.setup.platform="basic"}''',
    '''function frEquip(item){
  if(item.kind==="wallpaper")S.wallpaper=item.id;
  if(item.kind==="platform"){S.deco.platform=item.id;S.setup.platform="basic"}''')
rep('''Z(x.kind==="deco"||x.kind==="buddy"?"放進水缸":"馬上換上")''',
    '''Z(x.roomDeco?"掛到房間":x.kind==="deco"||x.kind==="buddy"?"放進水缸":"馬上換上")''')

# ---------- 6. the new items ----------
rep('''gradExtras();
''', r'''gradExtras();

/* ---- weekly shop items 2026-12-21: 冬天暖呼呼 (built in code) ---- */
function wkIgloo(){const g=new THREE.Group(),ice=M(0xf4faff,{roughness:.4,emissive:0x9fc4e0,emissiveIntensity:.22}),line=M(0xbcd8ee,{roughness:.5}),snow=M(0xffffff,{roughness:.9}),dark=M(0x2d4f6e,{roughness:.9});
  const base=mk(new THREE.CylinderGeometry(.56,.6,.05,32),snow,0,.025,0);base.scale.z=.9;g.add(base);
  const R=.4,cy=.05;ad(g,mk(new THREE.SphereGeometry(R,32,16,0,Math.PI*2,0,Math.PI/2),ice,0,cy,-.04));
  const els=[0,.36,.72,1.08,1.4];
  for(let k=1;k<4;k++){const e=els[k];ad(g,mk(new THREE.TorusGeometry(R*Math.cos(e)+.002,.011,6,40),line,0,cy+R*Math.sin(e),-.04)).rotation.x=Math.PI/2}
  for(let k=0;k<3;k++){const em=(els[k]+els[k+1])/2,n=[11,9,6][k],len=R*(els[k+1]-els[k])*.9;for(let i=0;i<n;i++){const th=(i+(k%2)*.5)/n*Math.PI*2;if(Math.abs(Math.sin(th/2))<.2&&k<2)continue;
    const sm=mk(RBox(.014,len,.012,.004),line,Math.sin(th)*R*Math.cos(em)*1.005,cy+R*Math.sin(em),-.04+Math.cos(th)*R*Math.cos(em)*1.005);sm.rotation.set(-em,th,0,"YXZ");g.add(sm)}}
  const tun=mk(new THREE.CylinderGeometry(.17,.17,.24,24,1,true,-Math.PI/2,Math.PI),M(0xeef7ff,{roughness:.4,side:THREE.DoubleSide}),0,cy,.42);tun.rotation.x=-Math.PI/2;g.add(tun);
  ad(g,mk(new THREE.CircleGeometry(.16,24,0,Math.PI),dark,0,cy,.36));
  ad(g,mk(new THREE.TorusGeometry(.17,.028,8,24,Math.PI),snow,0,cy,.54));
  for(const sx of [-1,1])ad(g,mk(RBox(.03,.02,.24,.01),line,sx*.17,cy+.01,.42));
  const pg=new THREE.Group(),nv=M(0x2b3442,{roughness:.55}),wh=M(0xfffdf7,{roughness:.6}),org=M(0xf7a23a,{roughness:.5}),red=M(0xe2463c,{roughness:.6}),blk=M(0x111111,{roughness:.3});
  ad(pg,mk(new THREE.SphereGeometry(.12,20,16),nv,0,.17,0)).scale.set(1,1.3,.95);
  ad(pg,mk(new THREE.SphereGeometry(.1,20,16),wh,0,.16,.04)).scale.set(.95,1.2,.75);
  ad(pg,mk(new THREE.SphereGeometry(.095,20,16),nv,0,.37,0));
  ad(pg,mk(new THREE.SphereGeometry(.07,16,12),wh,0,.36,.045)).scale.set(1.05,.9,.7);
  for(const sx of [-1,1]){ad(pg,mk(new THREE.SphereGeometry(.016,10,8),blk,sx*.032,.385,.093));ad(pg,mk(new THREE.SphereGeometry(.006,6,5),wh,sx*.032+.005,.392,.107));
    ad(pg,mk(new THREE.SphereGeometry(.014,8,6),M(0xffa6b8,{roughness:.6}),sx*.055,.355,.085)).scale.set(1,.6,.4);
    const fl=mk(new THREE.SphereGeometry(.06,12,10),nv,sx*.12,.2,0);fl.scale.set(.32,1,.7);fl.rotation.z=sx*.35;pg.add(fl);
    const ft=mk(new THREE.SphereGeometry(.04,12,8),org,sx*.045,.015,.05);ft.scale.set(1,.35,1.5);pg.add(ft)}
  const bk=mk(new THREE.ConeGeometry(.022,.055,10),org,0,.365,.115);bk.rotation.x=Math.PI/2;pg.add(bk);
  ad(pg,mk(new THREE.TorusGeometry(.082,.024,8,22),red,0,.295,0)).rotation.x=Math.PI/2;
  {const tl=mk(RBox(.05,.13,.02,.008),red,.05,.23,.085);tl.rotation.z=.25;pg.add(tl);ad(pg,mk(RBox(.052,.012,.022,.004),wh,.067,.18,.087)).rotation.z=.25}
  pg.position.set(.36,.04,.36);pg.rotation.y=-.45;g.add(pg);
  ad(g,mk(new THREE.SphereGeometry(.07,14,10),snow,-.36,.1,.34));ad(g,mk(new THREE.SphereGeometry(.05,14,10),snow,-.27,.08,.44));
  return g}
function wkClock(){const g=new THREE.Group(),sh=M(0x4f9e3e,{roughness:.5}),sh2=M(0x86c96a,{roughness:.45}),skin=M(0x9ad37f,{roughness:.6}),cream=M(0xfffaf0,{roughness:.5}),ink=M(0x2f3a33,{roughness:.5}),gold=M(0xf2c14e,{metalness:.35,roughness:.35});
  for(const [x,y] of [[-.4,.34],[.4,.34],[-.4,-.34],[.4,-.34]]){const f=mk(new THREE.SphereGeometry(.1,14,10),skin,x,y,-.01);f.scale.set(1.15,.85,.5);g.add(f)}
  {const t=mk(new THREE.ConeGeometry(.06,.14,12),skin,0,-.55,-.01);t.rotation.z=Math.PI;t.scale.z=.5;g.add(t)}
  const hd=mk(new THREE.SphereGeometry(.15,20,16),skin,0,.6,.01);hd.scale.set(1,.88,.7);g.add(hd);
  for(const sx of [-1,1]){ad(g,mk(new THREE.SphereGeometry(.024,10,8),ink,sx*.055,.63,.105));ad(g,mk(new THREE.SphereGeometry(.009,6,5),M(0xffffff),sx*.055+.008,.64,.125));ad(g,mk(new THREE.SphereGeometry(.022,8,6),M(0xffa6b8,{roughness:.6}),sx*.095,.575,.09)).scale.set(1,.6,.4)}
  ad(g,mk(new THREE.TorusGeometry(.035,.008,6,14,Math.PI),ink,0,.575,.11)).rotation.z=Math.PI;
  const sd=mk(new THREE.CylinderGeometry(.5,.5,.08,36),sh,0,0,0);sd.rotation.x=Math.PI/2;g.add(sd);
  for(let i=0;i<12;i++){const a=i/12*Math.PI*2,b=mk(new THREE.SphereGeometry(.07,12,8),i%2?sh2:sh,Math.sin(a)*.44,Math.cos(a)*.44,.03);b.scale.set(1,1,.45);g.add(b)}
  const fc=mk(new THREE.CylinderGeometry(.37,.37,.03,36),cream,0,0,.05);fc.rotation.x=Math.PI/2;g.add(fc);
  ad(g,mk(new THREE.TorusGeometry(.37,.018,8,40),gold,0,0,.066));
  for(let i=0;i<12;i++){const a=i/12*Math.PI*2,big=i%3===0,l=big?.07:.035,t=mk(RBox(big?.03:.016,l,.008,.003),big?sh:ink,Math.sin(a)*(.31-l/2),Math.cos(a)*(.31-l/2),.07);t.rotation.z=-a;g.add(t)}
  const hand=(nm,len,w,col,z,ang)=>{const h=new THREE.Group();h.name=nm;h.userData.wkHand=nm;h.position.set(0,0,z);ad(h,mk(RBox(w,len,.01,.004),col,0,len/2-.03,0));h.rotation.z=ang;g.add(h)};
  hand("wkH",.19,.035,ink,.078,-10/12*Math.PI*2);hand("wkM",.27,.024,ink,.088,-2/12*Math.PI*2);
  ad(g,mk(new THREE.SphereGeometry(.028,10,8),gold,0,0,.095)).scale.z=.5;
  return g}
function wkClockTick(){try{if(typeof roomDecoG==="undefined"||!roomDecoG.children.length)return;const t=tw(nowMs());
  roomDecoG.traverse(o=>{const k=o.userData&&o.userData.wkHand;if(k==="wkH")o.rotation.z=-((t.h%12)+t.mi/60)/12*Math.PI*2;else if(k==="wkM")o.rotation.z=-t.mi/60*Math.PI*2})}catch(e){}}
setInterval(wkClockTick,3000);
function wkPumpkin(){const g=new THREE.Group(),fl=M(0xe8700c,{roughness:.5}),fl2=M(0xef8412,{roughness:.5}),skin=M(0x2f5a2a,{roughness:.6}),seed=M(0xfff1c9,{roughness:.5});
  for(const [x,y,z,ry,rz,c] of [[-.2,0,-.06,.3,0,fl],[.19,0,.06,-.45,0,fl2],[-.02,0,.25,1.1,0,fl2],[.0,.22,-.02,.7,.35,fl]]){const p=new THREE.Group();
    ad(p,mk(RBox(.3,.24,.26,.06),c));ad(p,mk(RBox(.29,.22,.03,.012),skin,0,0,-.125));p.position.set(x,y+.12,z);p.rotation.set(0,ry,rz);g.add(p)}
  for(const [x,z] of [[.3,-.22],[-.34,.2]]){const s2=mk(new THREE.SphereGeometry(.035,10,8),seed,x,.02,z);s2.scale.set(1,.35,.6);g.add(s2)}
  return g}
var WK_FOODG={wk1221_pumpkin:wkPumpkin},WK_FEED=["wk1221_pumpkin"];
function wk1221(){
  Object.assign(NEWM,{wk1221_igloo:{h:.68,ry:-.25,gen:wkIgloo},wk1221_clock:{h:1.4,room:[-6.45,4.95,WALLZ+.08],gen:wkClock}});
  Object.assign(FLOORD,{wk1221_igloo:[1,.68]});
  FOODS.wk1221_pumpkin={name:"南瓜",full:8,mood:7,treat:true};
  FOOD_TXT.wk1221_pumpkin="點心。蒸熟的南瓜切成小塊，甜甜的，偶爾吃一點就好。";
  const items=[
    {id:"wk1221_igloo",kind:"deco",name:"冰屋小企鵝",days:3,price:10,isNew:1,d:"雪白的小冰屋，門口站著一隻圍紅圍巾的小企鵝。真的企鵝住在很冷的地方，這是裝飾品喔！"},
    {id:"wk1221_clock",kind:"deco",roomDeco:1,name:"小烏龜時鐘",days:3,price:10,isNew:1,d:"掛在房間牆上的烏龜時鐘，指針會跟著現在的時間走。"},
    {id:"wk1221_snow",kind:"wallpaper",name:"雪花壁紙",days:4,price:18,isNew:1,d:"淡藍色的牆上飄著白白的雪花，讓房間變成冬天。想換回原本的牆也可以。"},
    {id:"wk1221_pumpkin",kind:"food",name:"南瓜",days:2,price:3,isNew:1,d:"點心。蒸熟切成小塊的南瓜，甜甜的。"}];
  const at=SHOP.findIndex(x=>!x.xmas);SHOP.splice(at<0?0:at,0,...items);
}
wk1221();
''')

# ---------- 7. weekly announcement ----------
rep('''/* ================= Main loop ================= */''',
    '''NEWS.unshift({id:"news-weekly-2026-12-21",show(){
  const ims=["wk1221_igloo","wk1221_clock","wk1221_snow","wk1221_pumpkin"].map(k=>'<img src="'+thumb(k,160)+'" alt="">').join("");
  const v=openDialog('<div class="nrwrap" style="background:linear-gradient(180deg,#d8eaf6,#f4f9fd)"><div class="nrrow tk2">'+ims+'</div></div><h3>'+Z("本週新商品上架！")+"</h3><p>"+Z("天氣變冷了，星星商店來了冬天的新東西：冰屋小企鵝、小烏龜時鐘、雪花壁紙，還有甜甜的南瓜。")+'</p><div style="display:flex;justify-content:center"><button class="ybtn" id="newsGo">'+Z("去商店看看")+"</button></div>");
  v.querySelector("#newsGo").onclick=()=>{newsMark(this.id,true);closeSheet();shopCat="all";shopSel="wk1221_igloo";openShop()}}});

/* ================= Main loop ================= */''')

# ---------- 8. zhuyin for new characters / words ----------
ZY_ADD = {"南": "ㄋㄢˊ", "壁": "ㄅㄧˋ", "屋": "ㄨ", "款": "ㄎㄨㄢˇ", "熟": "ㄕㄡˊ", "牆": "ㄑㄧㄤˊ", "紙": "ㄓˇ", "蒸": "ㄓㄥ", "週": "ㄓㄡ", "鵝": "ㄜˊ"}
if ZY_ADD:
    add = "".join('"%s": "%s", ' % (k, v) for k, v in ZY_ADD.items())
    rep('const ZY = {', 'const ZY = {' + add)

open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
