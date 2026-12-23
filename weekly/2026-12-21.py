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
/* small builder: many shaded parts merged into one vertex-coloured mesh (one draw call) */
function wkB(){const P=[],N=[],C=[],I=[],m4=new THREE.Matrix4(),q=new THREE.Quaternion(),e=new THREE.Euler(),c=new THREE.Color(),d=new THREE.Color(),v=new V3();
  return{add(geo,col,p,r,s,ord){const g=geo.index?geo.clone():geo.clone();if(typeof s==="number")s=[s,s,s];
      e.set(...(r||[0,0,0]),ord||"XYZ");q.setFromEuler(e);m4.compose(new V3(...(p||[0,0,0])),q,new V3(...(s||[1,1,1])));
      const src=g.attributes.position,loc=typeof col==="function"?src.clone():null;g.applyMatrix4(m4);const b=P.length/3,A=g.attributes.position,B=g.attributes.normal;
      for(let i=0;i<A.count;i++){P.push(A.getX(i),A.getY(i),A.getZ(i));N.push(B.getX(i),B.getY(i),B.getZ(i));if(loc){v.fromBufferAttribute(loc,i);c.set(col(v))}else c.set(col);d.copy(c).convertSRGBToLinear();c.lerp(d,.5);C.push(c.r,c.g,c.b)}
      if(g.index)for(let i=0;i<g.index.count;i++)I.push(b+g.index.getX(i));else for(let i=0;i<A.count;i++)I.push(b+i);return this},
    mesh(o){const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(P,3));g.setAttribute("normal",new THREE.Float32BufferAttribute(N,3));g.setAttribute("color",new THREE.Float32BufferAttribute(C,3));g.setIndex(I);
      return new THREE.Mesh(g,new THREE.MeshStandardMaterial(Object.assign({color:0xffffff,vertexColors:true,roughness:.55,metalness:0},o||{})))}}}
function wkSph(r,a,b){return new THREE.SphereGeometry(r,a||20,b||14)}
/* wrap a rounded box onto a dome: one curved ice brick */
function wkBrick(R,w,h,d,th0,e0){const g=RBox(w,h,d,.018),A=g.attributes.position,B=g.attributes.normal,n=new V3(),eu=new THREE.Euler();
  for(let i=0;i<A.count;i++){const th=th0+A.getX(i)/(R*Math.cos(e0)),e=e0+A.getY(i)/R,r=R+A.getZ(i);A.setXYZ(i,r*Math.cos(e)*Math.sin(th),r*Math.sin(e),r*Math.cos(e)*Math.cos(th));
    n.fromBufferAttribute(B,i).applyEuler(eu.set(-e,th,0,"YXZ"));B.setXYZ(i,n.x,n.y,n.z)}return g}
function wkPenguin(){const nv=0x26303f,nv2=0x35435a,wh=0xfffdf6,org=0xf59a2e,red=0xe0453b,b=wkB();
  const body=latheG([[0,0],[.07,.004],[.112,.03],[.132,.08],[.134,.13],[.122,.19],[.098,.24],[.078,.27],[0,.285]],40);
  b.add(body,v=>{const a=Math.atan2(v.x,v.z),w=1.02-Math.pow(Math.abs(v.y-.12)/.2,2)*.45;return v.y>.012&&Math.abs(a)<w?wh:Math.abs(a)<w+.12?nv2:nv},[0,.03,0]);
  b.add(wkSph(.104,40,28),v=>{const fx=Math.abs(v.x),t=v.z>.02&&((Math.hypot(fx-.036,v.y+.004)<.047)||(Math.hypot(v.x,v.y+.05)<.058));return t?wh:nv},[0,.375,0],[0,0,0],[1.03,.96,.96]);
  for(const s of[-1,1]){
    b.add(wkSph(.0185,16,12),0x15181d,[s*.036,.383,.092],0,[1,1.2,.6]);b.add(wkSph(.0065,8,6),0xffffff,[s*.036+.006,.391,.1025]);b.add(wkSph(.0035,6,5),0xffffff,[s*.036-.006,.376,.103]);
    b.add(wkSph(.017,12,8),0xffa3b5,[s*.066,.352,.079],[0,s*.6,0],[1,.6,.35]);
    b.add(wkSph(.07,16,14),v=>v.x*s<-.03?nv2:nv,[s*.137,.2,.006],[0,0,s*.5],[.26,1.15,.62]);
    b.add(wkSph(.042,16,10),org,[s*.052,.018,.052],[0,s*.25,0],[1,.38,1.35]);
    for(const t of[-1,0,1])b.add(wkSph(.015,10,8),0xffb04a,[s*.052+t*.022+s*.013,.016,.104-Math.abs(t)*.006],0,[.9,.7,1.2])}
  b.add(new THREE.ConeGeometry(.024,.05,16),org,[0,.36,.118],[Math.PI/2,0,0],[1.15,1,.7]);b.add(new THREE.ConeGeometry(.018,.03,14),0xd97f1d,[0,.349,.108],[Math.PI/2,0,0],[1,1,.5]);
  b.add(wkSph(.03,12,8),nv,[0,.06,-.13],[.5,0,0],[1,.5,1.1]);
  /* knitted scarf: ridged ring, two tails with stripes and a fringe */
  for(let i=0;i<26;i++){const a=i/26*Math.PI*2;b.add(wkSph(.026,10,8),i%2?red:0xf0665a,[Math.sin(a)*.083,.302+Math.sin(a*2)*.004,Math.cos(a)*.083],[0,a,0],[.62,.95,.8])}
  const tail=(x,z,ry,rz,n)=>{for(let i=0;i<n;i++){const y=.285-i*.024;b.add(RBox(.05,.026,.018,.007),i===n-2?wh:i%2?red:0xf0665a,[x+Math.sin(rz)*(i*.024),y,z+.006*i+.004],[0,ry,rz])}
    for(const f of[-1,0,1])b.add(new THREE.CylinderGeometry(.004,.005,.024,6),red,[x+Math.sin(rz)*(n*.024)+f*.016,.285-n*.024+.006,z+.006*n+.006],[0,0,rz])};
  tail(.045,.094,.35,.12,6);tail(.075,.08,.65,.3,4);
  /* bobble hat */
  b.add(new THREE.SphereGeometry(.102,32,12,0,Math.PI*2,0,Math.PI*.42),v=>v.y>.052&&v.y<.072?wh:0x4a90d0,[0,.392,-.008],[-.16,0,0],[1.04,1.02,1.02]);
  for(let i=0;i<28;i++){const a=i/28*Math.PI*2,y=.425-Math.cos(a)*.016*-1;b.add(wkSph(.015,8,8),i%2?wh:0xdfeefa,[Math.sin(a)*.099,y+.003,Math.cos(a)*.097-.012],[0,a,0],[.75,1.25,.8])}
  for(let i=0;i<22;i++){const y=1-2*(i+.5)/22,r=Math.sqrt(1-y*y),a=i*2.4;b.add(wkSph(.017,8,6),i%3?wh:0xe4f0fb,[Math.cos(a)*r*.022,.508+y*.022,Math.sin(a)*r*.022-.026])}
  return b.mesh({roughness:.62,emissive:0xffffff,emissiveIntensity:.03})}
function wkIgloo(){const g=new THREE.Group(),b=wkB(),tint=[0xe6f3fc,0xd3e8f7,0xc2def2,0xdceefa,0xcbe3f5],R=.4,cz=-.06,cy=.05;let sd=7;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;
  /* soft uneven snow bank */
  const bank=latheG([[0,.062],[.3,.064],[.46,.058],[.55,.045],[.61,.022],[.63,0]],72);{const A=bank.attributes.position;for(let i=0;i<A.count;i++){const x=A.getX(i),z=A.getZ(i),a=Math.atan2(z,x),k=1+.045*Math.sin(a*3+1)+.03*Math.sin(a*7),r=Math.hypot(x,z);A.setXYZ(i,x*k,A.getY(i)*(1+.25*Math.sin(a*5+r*9)*(r>.35?1:0)),z*k*.94)}bank.computeVertexNormals()}
  /* lathe runs from the centre outwards, so flip if the normals point down */
  {const B=bank.attributes.normal;let up=0;for(let i=0;i<B.count;i++)up+=B.getY(i);if(up<0){for(let i=0;i<B.count;i++)B.setXYZ(i,-B.getX(i),-B.getY(i),-B.getZ(i));const I=bank.index.array;for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}}}
  b.add(bank,0xffffff);
  /* blue core shows through the joints */
  b.add(new THREE.SphereGeometry(R-.028,36,16,0,Math.PI*2,0,Math.PI/2),0x7fb2d8,[0,cy,cz]);
  const rows=[[.15,12],[.45,11],[.75,8],[1.04,6]],hh=.29;
  rows.forEach(([e,n],k)=>{const w=2*Math.PI*R*Math.cos(e)/n;for(let i=0;i<n;i++){const th=(i+(k%2)*.5)/n*Math.PI*2,a=Math.atan2(Math.sin(th),Math.cos(th));if(k<1&&Math.abs(a)<.3)continue;
    b.add(wkBrick(R,w-.018,hh*R-.015,.05+rn()*.014,th,e),tint[Math.floor(rn()*5)],[0,cy,cz])}});
  b.add(new THREE.SphereGeometry(R+.022,28,8,0,Math.PI*2,0,.36),0xffffff,[0,cy+.004,cz]);
  for(let i=0;i<7;i++){const a=i/7*6.283+.3;b.add(wkSph(.05,12,8),0xffffff,[Math.sin(a)*.135,cy+R*.935,cz+Math.cos(a)*.135],0,[1.1,.42,1.1])}
  /* entrance: two arches of wedge bricks */
  for(const [z,ro,d] of[[.385,.178,.1],[.49,.186,.1]])for(let i=0;i<7;i++){const a=(i+.5)/7*Math.PI;b.add(RBox(.088,.058,d,.014),tint[(i*2+(z>.4?1:0))%5],[Math.cos(a)*ro,cy+Math.sin(a)*ro,z],[0,0,a-Math.PI/2])}
  for(let i=0;i<9;i++){const a=(i+.5)/9*Math.PI;b.add(wkSph(.034,12,8),0xffffff,[Math.cos(a)*.215,cy+Math.sin(a)*.215,.485],0,[1.15,.62+.2*Math.sin(i*2.1),1.35])}
  [[-.085,.05],[-.045,.075],[.0,.045],[.05,.07],[.09,.04]].forEach(([x,l])=>b.add(new THREE.ConeGeometry(.011,l,8),0xcfe8f8,[x,cy+Math.sqrt(.16*.16-x*x)-l/2+.008,.535],[Math.PI,0,0]));
  /* snowballs and a little snowy pine */
  for(const [x,y,z,r] of[[-.36,.1,.36,.066],[-.26,.088,.43,.05],[-.325,.168,.405,.044]])b.add(wkSph(r,18,14),0xffffff,[x,y,z]);
  b.add(new THREE.CylinderGeometry(.022,.028,.1,10),0x8a5a3b,[-.47,.09,-.02]);
  [[.115,.15,.17],[.092,.14,.26],[.066,.13,.345]].forEach(([r,h,y],k)=>{const cone=new THREE.ConeGeometry(r,h,14,4);b.add(cone,v=>v.y>h*.18?0xffffff:[0x3f8f55,0x4aa062,0x58b070][k],[-.47,y,-.02]);
    for(let i=0;i<7;i++){const a=i/7*6.283+k;b.add(wkSph(.02,8,6),i%2?0xffffff:0x4aa062,[-.47+Math.sin(a)*r*.92,y-h*.46,-.02+Math.cos(a)*r*.92],0,[1,.6,1])}});
  b.add(gdStar(.034,.014),0xffd34d,[-.47,.43,-.02]);
  g.add(b.mesh({roughness:.42,emissive:0xa9cbe4,emissiveIntensity:.1}));
  /* warm light inside */
  {const c=new THREE.CircleGeometry(.158,28,0,Math.PI),A=c.attributes.position,col=[],k=new THREE.Color(),k2=new THREE.Color(0x355a80),k3=new THREE.Color(0xffd27a);const rg=new THREE.RingGeometry(.001,.158,28,6,0,Math.PI),RA=rg.attributes.position;
    for(let i=0;i<RA.count;i++){const t=Math.min(1,Math.hypot(RA.getX(i),RA.getY(i)-.03)/.135);k.copy(k3).lerp(k2,t*t);col.push(k.r,k.g,k.b)}rg.setAttribute("color",new THREE.Float32BufferAttribute(col,3));
    const m=new THREE.Mesh(rg,new THREE.MeshStandardMaterial({color:0xffffff,vertexColors:true,roughness:1,emissive:0xffb84d,emissiveIntensity:.18}));m.position.set(0,cy,.4);g.add(m)}
  const p=wkPenguin();p.position.set(.37,.05,.37);p.rotation.y=.12;p.scale.setScalar(1.04);g.add(p);
  return g}
function wkClock(){const g=new THREE.Group(),b=wkB(),G=0x4c9a3c,G2=0x7cc25f,G3=0x3b7f30,sk=0x93cf78,sk2=0xb4e39b,yl=0xf6e27a,ink=0x24302a;
  /* shell: domed rim, twelve scutes with a raised light centre, beaded edge */
  const rim=latheG([[.36,.0],[.37,.055],[.4,.085],[.45,.088],[.5,.06],[.53,.02],[.535,-.02],[.5,-.05],[0,-.05]],64);rim.rotateX(Math.PI/2);
  {const B=rim.attributes.normal,A=rim.attributes.position;let o=0;for(let i=0;i<B.count;i++)if(A.getZ(i)>.07)o+=B.getZ(i);if(o<0){for(let i=0;i<B.count;i++)B.setXYZ(i,-B.getX(i),-B.getY(i),-B.getZ(i));const I=rim.index.array;for(let i=0;i<I.length;i+=3){const t=I[i];I[i]=I[i+1];I[i+1]=t}}}
  b.add(rim,G3);
  for(let i=0;i<12;i++){const a=(i+.5)/12*Math.PI*2,x=Math.sin(a),y=Math.cos(a);
    b.add(RBox(.205,.112,.06,.026),i%2?G:0x57a845,[x*.446,y*.446,.062],[0,0,-a]);b.add(RBox(.125,.058,.03,.014),G2,[x*.446,y*.446,.09],[0,0,-a]);b.add(RBox(.07,.024,.02,.009),yl,[x*.446,y*.446,.104],[0,0,-a])}
  for(let i=0;i<36;i++){const a=i/36*Math.PI*2;b.add(wkSph(.021,10,8),i%3?G2:yl,[Math.sin(a)*.523,Math.cos(a)*.523,.02],0,[1,1,.8])}
  /* legs with toes, tail */
  for(const sx of[-1,1])for(const sy of[-1,1]){const a=Math.atan2(sy*.40,sx*.44),px=sx*.47,py=sy*.42;b.add(wkSph(.115,20,14),v=>Math.sin(v.x*70)*Math.sin(v.y*70)>.45?0x7dbb62:sk,[px,py,-.005],[0,0,a],[1.25,.82,.5]);
    for(const t of[-1,0,1]){const ta=a+t*.42;b.add(wkSph(.034,12,8),sk2,[px+Math.cos(ta)*.125,py+Math.sin(ta)*.125,.006],0,[1,1,.75]);b.add(new THREE.ConeGeometry(.011,.03,8),0xfff3d6,[px+Math.cos(ta)*.163,py+Math.sin(ta)*.163,.008],[0,0,ta-Math.PI/2])}}
  b.add(new THREE.ConeGeometry(.06,.17,16),sk,[.01,-.6,-.005],[0,0,Math.PI+.12],[1,1,.55]);
  /* head with map-turtle stripes, big eyes, smile, bow */
  b.add(new THREE.CylinderGeometry(.09,.11,.16,20),sk,[0,.545,-.005],0,[1,1,.6]);
  b.add(wkSph(.172,40,28),v=>{const y=v.y,x=Math.abs(v.x);if(v.z>0&&y>.07&&(x<.012||Math.abs(x-.05)<.008))return yl;if(v.z>-.02&&x>.105&&Math.abs(y+.035+(x-.1)*.5)<.0085)return yl;return y<-.06?sk2:sk},[0,.7,.012],0,[1.04,.9,.74]);
  for(const s of[-1,1]){b.add(wkSph(.05,20,16),0xffffff,[s*.07,.725,.1],0,[.95,1.12,.62]);b.add(wkSph(.034,18,14),0x6b3f1d,[s*.066,.722,.121],0,[.95,1.12,.45]);b.add(wkSph(.022,14,12),0x14100c,[s*.065,.722,.131],0,[1,1.15,.4]);b.add(wkSph(.0105,8,6),0xffffff,[s*.065+.011,.737,.139]);b.add(wkSph(.005,8,6),0xffffff,[s*.065-.009,.71,.139]);
    b.add(new THREE.SphereGeometry(.054,20,8,0,Math.PI*2,0,.82),0x7dbb62,[s*.07,.728,.099],[.1,0,-s*.12],[.98,1.12,.66]);
    b.add(wkSph(.026,12,8),0xff9fb2,[s*.122,.665,.082],[0,s*.6,0],[1,.6,.4]);b.add(wkSph(.0055,6,5),ink,[s*.013,.683,.139])}
  b.add(new THREE.TorusGeometry(.036,.0062,8,20,Math.PI),ink,[0,.664,.129],[-.12,0,Math.PI]);
  for(const s of[-1,1]){b.add(wkSph(.052,16,12),v=>Math.abs(v.y)<.008?0xffb3c1:0xf0647c,[s*.052,.862,.03],[0,0,s*.35],[1.05,.72,.5])}b.add(wkSph(.021,12,10),0xffd34d,[0,.858,.05]);
  g.add(b.mesh({roughness:.5}));
  /* dial */
  const tex=cvTex(512,512,(x,w,h)=>{const q=x.createRadialGradient(256,230,40,256,256,256);q.addColorStop(0,"#fffdf6");q.addColorStop(.8,"#fff6df");q.addColorStop(1,"#f2e2ba");x.fillStyle=q;x.fillRect(0,0,w,h);
    x.save();x.translate(256,256);x.globalAlpha=.16;x.fillStyle="#7cc25f";for(let i=0;i<6;i++){x.save();x.rotate(i*Math.PI/3);x.beginPath();x.ellipse(0,-62,24,44,0,0,7);x.fill();x.restore()}x.globalAlpha=1;
    for(let i=0;i<60;i++){x.save();x.rotate(i*Math.PI/30);x.fillStyle=i%5?"#c9b88f":"#4c9a3c";x.beginPath();if(i%5)x.arc(0,-236,3,0,7);else x.arc(0,-235,7,0,7);x.fill();x.restore()}
    x.textAlign="center";x.textBaseline="middle";for(let n=1;n<=12;n++){const a=n*Math.PI/6,big=n%3===0;x.font="900 "+(big?66:50)+"px ui-rounded,'Arial Rounded MT Bold',system-ui,sans-serif";x.fillStyle=big?"#2f7a2a":"#4a3b28";x.fillText(n,Math.sin(a)*190,-Math.cos(a)*190+3)}x.restore()});
  const face=mk(new THREE.CircleGeometry(.365,56),new THREE.MeshStandardMaterial({map:tex,roughness:.55}),0,0,.062);g.add(face);
  const bz=wkB();bz.add(new THREE.TorusGeometry(.37,.02,12,64),0xf2c14e,[0,0,.084]);bz.add(new THREE.TorusGeometry(.348,.007,8,64),0xffe39a,[0,0,.082]);g.add(bz.mesh({metalness:.4,roughness:.3}));
  const hand=(nm,len,w,col,z,ang)=>{const h=new THREE.Group();h.name=nm;h.userData.wkHand=nm;h.position.set(0,0,z);const k=wkB();
    const s=new THREE.Shape();s.moveTo(-w*.35,-.045);s.lineTo(w*.35,-.045);s.lineTo(w*.5,len*.62);s.quadraticCurveTo(w*1.15,len*.78,0,len);s.quadraticCurveTo(-w*1.15,len*.78,-w*.5,len*.62);s.closePath();
    k.add(new THREE.ExtrudeGeometry(s,{depth:.007,bevelEnabled:true,bevelThickness:.003,bevelSize:.003,bevelSegments:2,curveSegments:10}),col);h.add(k.mesh({roughness:.4}));h.rotation.z=ang;g.add(h)};
  hand("wkH",.185,.044,0x2f7a2a,.078,-10/12*Math.PI*2);hand("wkM",.275,.034,0xe9663f,.094,-2/12*Math.PI*2);
  {const c=wkB();c.add(wkSph(.034,18,12),0xf2c14e,[0,0,.108],0,[1,1,.5]);c.add(wkSph(.016,12,8),0xffe9b0,[0,0,.121],0,[1,1,.5]);g.add(c.mesh({metalness:.35,roughness:.3}))}
  return g}
function wkClockTick(){try{if(typeof roomDecoG==="undefined"||!roomDecoG.children.length)return;const t=tw(nowMs());
  roomDecoG.traverse(o=>{const k=o.userData&&o.userData.wkHand;if(k==="wkH")o.rotation.z=-((t.h%12)+t.mi/60)/12*Math.PI*2;else if(k==="wkM")o.rotation.z=-t.mi/60*Math.PI*2})}catch(e){}}
setInterval(wkClockTick,3000);
function wkPumpkin(){const b=wkB(),fl=0xee7a10,fl2=0xf89a28,sk=0x2f6331,sk2=0x4d8447,seed=0xfff0c4;
  /* crescent slice: outer arc with ribbed green skin, soft scooped inside */
  const slice=(len,ro,ri)=>{const s=new THREE.Shape(),a0=Math.PI/2-len/2,a1=Math.PI/2+len/2;s.absarc(0,0,ro,a0,a1,false);s.absarc(0,.02,ri,a1-.1,a0+.1,true);s.closePath();return s},ex=(s,d,bv)=>{const g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:bv,bevelSize:bv,bevelSegments:4,curveSegments:22});g.translate(0,0,-d/2);return g};
  const put=(p,r,len,sc)=>{const g3=new THREE.Group();g3.position.set(...p);g3.rotation.set(...r);g3.scale.setScalar(sc);g3.updateMatrix();const T=(g,c)=>{const h=g.clone();if(typeof c==="function"){const f=c;const L=h.attributes.position.clone(),v=new V3();let i=0;h.applyMatrix4(g3.matrix);b.add(h,()=>{v.fromBufferAttribute(L,i++);return f(v)})}else{h.applyMatrix4(g3.matrix);b.add(h,c)}};
    T(ex(slice(len,.4,.235),.17,.02),v=>Math.hypot(v.x,v.y)<.27?fl2:Math.sin(Math.atan2(v.y,v.x)*26+v.z*20)>.75?0xe57d12:fl);
    /* one continuous skin with soft ribs */
    {const h=new THREE.BoxGeometry(1,.05,.225,44,3,8),A=h.attributes.position;for(let i=0;i<A.count;i++){const t=A.getX(i),a=Math.PI/2-t*(len+.05),e=Math.min(1,(.5-Math.abs(t))*14),zz=A.getZ(i),o=A.getY(i)>0?1:0,rib=o*.022*Math.abs(Math.sin((t+.5)*Math.PI*Math.round(len/.34)))*e-o*(1-e)*.018-o*Math.pow(Math.abs(zz)/.1125,6)*.018,r=.422+A.getY(i)+rib;A.setXYZ(i,Math.cos(a)*r,Math.sin(a)*r,zz)}h.computeVertexNormals();
      T(h,v=>{const a=(Math.PI/2-Math.atan2(v.y,v.x))/(len+.05)+.5;return Math.abs(Math.sin(a*Math.PI*Math.round(len/.34)))<.28?0x24502a:Math.sin(v.z*60+a*40)>.55?sk2:sk})}
    for(let i=0;i<4;i++){const a=Math.PI/2-len*.3+i/3*len*.6,g=wkSph(.03,12,8);g.scale(1,.45,.6);g.rotateZ(a+.5);g.translate(Math.cos(a)*.25,.015+Math.sin(a)*.25,(i%2?.045:-.04));T(g,seed)}};
  put([-.16,-.185,-.02],[0,.35,0],1.75,1);put([.2,-.155,.2],[-.12,-.55,.06],1.45,.82);
  const cube=(x,y,z,ry,rz,s)=>{b.add(RBox(.17*s,.15*s,.16*s,.03),fl2,[x,y,z],[0,ry,rz]);b.add(RBox(.165*s,.03*s,.155*s,.012),sk,[x-Math.sin(rz)*.08*s,y+.078*s,z],[0,ry,rz])};
  cube(-.3,.075,.27,.4,0,1);cube(.02,.07,.4,-.5,0,.9);
  for(const [x,z,r] of[[.36,.42,.4],[-.44,.1,1.2],[-.1,.5,2.2]])b.add(wkSph(.034,12,8),seed,[x,.014,z],[0,r,0],[1.2,.4,.7]);
  return b.mesh({roughness:.45})}
var WK_FOODG={wk1221_pumpkin:wkPumpkin},WK_FEED=["wk1221_pumpkin"];
function wk1221(){
  Object.assign(NEWM,{wk1221_igloo:{h:.68,ry:-.25,gen:wkIgloo},wk1221_clock:{h:1.5,room:[-7.3,4.75,WALLZ+.08],gen:wkClock}});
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
