# -*- coding: utf-8 -*-
"""Weekly shop items 2026-12-28 (新年快樂).
Usage: python3 weekly/2026-12-28.py index.html beta.html
Reads the first file, applies exact string replacements (each must occur exactly once), writes the second.
Adds: 小海馬 (buddy, swims upright), 許願星星瓶 (tank deco), 新年小月曆 (room deco, shows today's date),
彩色紙花壁紙 (wallpaper, new pat "confetti"), and a weekly announcement.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:120])
    s = s.replace(old, new)


# ---------- 1. wallpaper data ----------
rep('''  wk1221_snow:{wall:"#d8eaf6",stripe:"rgba(255,255,255,.3)",pat:"snow",patC:"#ffffff",dotC:"rgba(0,0,0,0)",dot2:"#bcd9ee",tw:"#f4f8fb"}
};''',
    '''  wk1221_snow:{wall:"#d8eaf6",stripe:"rgba(255,255,255,.3)",pat:"snow",patC:"#ffffff",dotC:"rgba(0,0,0,0)",dot2:"#bcd9ee",tw:"#f4f8fb"},
  wk1228_confetti:{wall:"#fff3e2",stripe:"rgba(255,255,255,.4)",pat:"confetti",patC:"#ff8fb1",dotC:"rgba(0,0,0,0)",dot2:"#ffd36b",tw:"#fffaf2"}
};''')

# ---------- 2. new wall pattern: party confetti (pieces stay inside the tile so it repeats without seams) ----------
rep('''    if(T.pat!=="none"){x.fillStyle=T.dotC;for(const [a,b] of [[192,64],[64,192]])if(T.pat!=="star")''',
    '''    if(T.pat==="confetti"){const C=[T.patC,"#ffc94a","#7cc7f2","#8fd98a","#b9a2f0","#ff9f6b"];let sd=11;const r=()=>(sd=(sd*16807)%2147483647)/2147483647,P=[];
      for(let k=0;k<600&&P.length<17;k++){const px=14+r()*228,py=14+r()*228;if(P.every(q=>Math.hypot(q[0]-px,q[1]-py)>44))P.push([px,py])}
      P.forEach(([px,py],i)=>{const c=C[i%C.length],t=i%5;x.save();x.translate(px,py);x.rotate(r()*6.283);x.fillStyle=c;x.strokeStyle=c;x.lineCap="round";x.lineJoin="round";
        if(t===0||t===3){x.beginPath();x.moveTo(-7,-3.5);x.lineTo(7,-3.5);x.lineTo(7,3.5);x.lineTo(-7,3.5);x.closePath();x.fill()}
        else if(t===1){x.beginPath();x.arc(0,0,4.6,0,7);x.fill()}
        else if(t===2){x.lineWidth=3;x.beginPath();for(let u=0;u<=20;u++){const xx=-13+u*1.3,yy=Math.sin(u*.62)*4;u?x.lineTo(xx,yy):x.moveTo(xx,yy)}x.stroke()}
        else{x.beginPath();for(let j=0;j<10;j++){const a=j/10*Math.PI*2-Math.PI/2,rr=j%2?3.4:8;x.lineTo(Math.cos(a)*rr,Math.sin(a)*rr)}x.closePath();x.fill()}
        x.restore()})}
    if(T.pat!=="none"){x.fillStyle=T.dotC;for(const [a,b] of [[192,64],[64,192]])if(T.pat!=="star")''')

# ---------- 3. thumbnails for weekly buddies (they are not NEWM props) ----------
rep('''function itemModel(id){
  if(typeof WK_FOODG!=="undefined"&&WK_FOODG[id])return WK_FOODG[id]();''',
    '''function itemModel(id){
  if(typeof WK_FOODG!=="undefined"&&WK_FOODG[id])return WK_FOODG[id]();
  if(typeof WK_ITEMG!=="undefined"&&WK_ITEMG[id])return WK_ITEMG[id]();''')

# ---------- 4. buddies: seahorses drift upright, slowly, with a fluttering back fin ----------
rep('''  if(S.deco.cherry)for(let i=0;i<4;i++){const m=shrimpModel();''',
    '''  if(S.deco.wk1228_seahorse&&typeof wkSeahorse==="function")for(let i=0;i<2;i++){const m=wkSeahorse(i);tankG.add(m);buddies.push({m,k:"wksh",ph:Math.random()*6,c:new V3(i?-1.7:-.4,i?1.0:1.35,i?-.35:.3),r:.55+Math.random()*.35,sp:.13+Math.random()*.06,off:i*2.3,ry:0})}
  if(S.deco.cherry)for(let i=0;i<4;i++){const m=shrimpModel();''')
rep('''  buddies.forEach((b,i)=>{
    if(b.k==="fish"){''',
    '''  buddies.forEach((b,i)=>{
    if(b.k==="wksh"){b.ph+=dt*b.sp;
      const x=b.c.x+Math.sin(b.ph+b.off)*b.r*1.4,z=b.c.z+Math.sin(b.ph*.63+b.off)*.45,y=b.c.y+Math.sin(tt*.6+b.off)*.18;
      /* keep a clear ring around the turtle: take the nearest free spot inside the glass, and glide there */
      const R=1.3,cx=b.m.position.x,cz=b.m.position.z;let gx=clamp(x,-2.6,1.1),gz=clamp(z,-1,1),best=1e9;
      if(Math.hypot(gx-tur.pos.x,gz-tur.pos.z)<R){const ox=gx,oz=gz;for(let k=0;k<24;k++){const an=k/24*Math.PI*2,qx=tur.pos.x+Math.sin(an)*R,qz=tur.pos.z+Math.cos(an)*R;if(qx<-2.6||qx>1.1||qz<-1||qz>1)continue;const c=Math.hypot(qx-ox,qz-oz)+Math.hypot(qx-cx,qz-cz)*.8;if(c<best){best=c;gx=qx;gz=qz}}}
      if(!b.init){b.init=1;b.m.position.set(gx,y,gz)}
      const near=Math.hypot(cx-tur.pos.x,cz-tur.pos.z)<R*.9,kk=Math.min(1,dt*(near?3.2:1.3)),py=clamp(y,.62,WY-.4);let px=b.m.position.x+(gx-b.m.position.x)*kk,pz=b.m.position.z+(gz-b.m.position.z)*kk;
      {const ex=px-tur.pos.x,ez=pz-tur.pos.z,ed=Math.hypot(ex,ez)||.01;if(ed<.95){px=clamp(tur.pos.x+ex/ed*Math.min(.95,ed+dt*1.2),-2.7,1.2);pz=clamp(tur.pos.z+ez/ed*Math.min(.95,ed+dt*1.2),-1.05,1.05)}}
      const vx=px-b.m.position.x,vz=pz-b.m.position.z;b.m.position.set(px,py,pz);
      if(vx*vx+vz*vz>1e-8){let a=Math.atan2(vx,vz)-b.ry;a=Math.atan2(Math.sin(a),Math.cos(a));b.ry+=a*Math.min(1,dt*1.5)}
      b.m.rotation.set(Math.sin(tt*.6+b.off)*.07,b.ry,Math.sin(tt*.9+b.off)*.04);
      const u=b.m.userData;if(u.fin)u.fin.rotation.y=Math.sin(tt*14+i*1.7)*.45;if(u.tail)u.tail.rotation.x=Math.sin(tt*.9+b.off)*.08;return}
    if(b.k==="fish"){''')

# ---------- 5. the new items ----------
rep('''wk1221();
''', r'''wk1221();

/* ---- weekly shop items 2026-12-28: 新年快樂 (built in code) ---- */
function wkSeahorse(k){const C=[[0xff8fb1,0xffd0dd,0xe86a93,0xffe08a],[0xffc94a,0xfff0a8,0xe9a52a,0x9ad8ff]][k%2],[c1,c2,c3,cf]=C,g=new THREE.Group(),inner=new THREE.Group(),b=wkB();
  /* body: a chain of soft beads along a curved spine, belly lighter, faint rings */
  const sp=new THREE.CatmullRomCurve3([[.015,.338],[.032,.29],[.036,.235],[.026,.18],[.006,.13],[-.012,.085],[-.018,.045],[-.012,.01],[.006,-.018],[.03,-.032],[.05,-.022],[.054,.002],[.04,.014],[.026,.006],[.024,-.006]].map(([z,y])=>new V3(0,y,z)));
  const rad=t=>t<.22?.046+t/.22*.018:t<.5?.064-(t-.22)/.28*.03:t<.72?.034-(t-.5)/.22*.016:.018-(t-.72)/.28*.008,N=64;
  for(let i=0;i<=N;i++){const t=i/N,p=sp.getPoint(t),r=rad(t),tn=sp.getTangent(t);
    b.add(wkSph(r,16,12),v=>v.z>r*.25&&t<.6?c2:i%5===0&&t<.7?c3:c1,[0,p.y,p.z],[Math.atan2(tn.z,tn.y),0,0],[.86,1,1])}
  /* little spikes along the back */
  for(let i=1;i<9;i++){const t=i*.07,p=sp.getPoint(t),tn=sp.getTangent(t),r=rad(t);b.add(new THREE.ConeGeometry(.011,.03,8),c3,[0,p.y+tn.z*r*.95,p.z-tn.y*r*.95],[-Math.PI/2+Math.atan2(tn.z,tn.y)*-1,0,0])}
  /* head, snout, crown */
  b.add(wkSph(.058,24,18),v=>v.y<-.02&&v.z>0?c2:c1,[0,.392,.046],[.25,0,0],[.88,1,1.08]);
  b.add(new THREE.CylinderGeometry(.015,.022,.09,14),c1,[0,.38,.125],[Math.PI/2+.12,0,0]);
  b.add(wkSph(.019,12,10),c3,[0,.374,.17],0,[1,.9,.7]);
  for(const [z,y,h] of[[.01,.452,.04],[.032,.448,.032],[-.012,.446,.03]])b.add(new THREE.ConeGeometry(.014,h,10),cf,[0,y,z],[-.25,0,0]);
  for(const s of[-1,1]){b.add(wkSph(.024,16,12),0xffffff,[s*.04,.405,.07],0,[.55,1,1]);b.add(wkSph(.016,12,10),0x1a1410,[s*.05,.405,.074],0,[.5,1,1]);
    b.add(wkSph(.0055,8,6),0xffffff,[s*.056,.413,.08]);b.add(wkSph(.014,10,8),0xff9fb6,[s*.042,.367,.083],0,[.4,.7,1]);
    b.add(wkSph(.022,12,8),cf,[s*.038,.342,-.002],[0,0,s*.4],[.35,1,.8])}
  const body=b.mesh({roughness:.45,emissive:0xffffff,emissiveIntensity:.04});inner.add(body);
  /* back fin: translucent fan that flutters */
  {const sh=new THREE.Shape();sh.moveTo(0,-.055);sh.quadraticCurveTo(.075,-.04,.075,0);sh.quadraticCurveTo(.075,.045,0,.06);sh.closePath();
    const fg=new THREE.ShapeGeometry(sh,12);fg.rotateY(Math.PI/2);const fin=new THREE.Mesh(fg,new THREE.MeshStandardMaterial({color:cf,transparent:true,opacity:.8,side:THREE.DoubleSide,roughness:.4}));
    const fp=new THREE.Group();fp.position.set(0,.2,-.022);fp.add(fin);inner.add(fp);g.userData.fin=fp;
    for(let i=-2;i<=2;i++){const ray=mk(new THREE.CylinderGeometry(.0025,.0025,.07,4),M(cf,{roughness:.4}),0,i*.02,-.036);ray.rotation.x=Math.PI/2+i*.25;fp.add(ray)}}
  inner.position.y=-.2;inner.scale.setScalar(1);g.add(inner);g.scale.setScalar(1.05);
  g.traverse(o=>{if(o.isMesh)o.castShadow=true});return g}
function wkSeahorsePair(){const g=new THREE.Group();const a=wkSeahorse(0),b=wkSeahorse(1);a.position.set(-.09,.03,0);a.rotation.y=-1.1;b.position.set(.11,-.03,-.1);b.rotation.y=-1.0;b.scale.setScalar(.75);g.add(a,b);return g}
function wkWishJar(){const g=new THREE.Group(),b=wkB(),P=[0xff8fb1,0xffd34d,0x8fe0b0,0x8fd0ff,0xc7a8f5,0xffa86b,0xfff2a8];let sd=28;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  /* puffy paper stars packed inside */
  const star=(x,y,z,s,c)=>b.add(gdStar(.034*s,.026*s),c,[x,y,z],[r()*6.3,r()*6.3,r()*6.3]);
  for(let i=0,n=0;i<900&&n<70;i++){const y=.04+r()*.3,lim=.2-(y<.06?.03:0),a=r()*6.283,rr=Math.sqrt(r())*lim;if(y>.27&&r()<.5)continue;star(Math.cos(a)*rr,y,Math.sin(a)*rr,1,P[n%P.length]);n++}
  for(let i=0;i<14;i++){const a=i/14*6.283+r()*.3,rr=.08+r()*.11;star(Math.cos(a)*rr,.33+r()*.03,Math.sin(a)*rr,1.05,P[(i*3)%P.length])}
  /* cork, ribbon with a bow, a round tag with a star */
  b.add(new THREE.CylinderGeometry(.118,.106,.085,24),v=>Math.sin(v.x*90)*Math.sin(v.z*90+v.y*40)>.6?0xb4824f:0xd2a46c,[0,.668,0]);
  b.add(new THREE.CylinderGeometry(.12,.12,.012,24),0xc4935c,[0,.709,0]);
  b.add(new THREE.TorusGeometry(.128,.014,10,40),0xff6f91,[0,.585,0],[Math.PI/2,0,0]);
  for(const s of[-1,1]){b.add(new THREE.TorusGeometry(.04,.013,8,20),0xff6f91,[s*.045,.59,.14],[0,s*.35,s*.25],[1.25,.75,1]);
    b.add(RBox(.022,.085,.01,.004),0xff5a80,[s*.03,.535,.14],[0,0,s*.35])}
  b.add(wkSph(.02,10,8),0xff5a80,[0,.59,.142]);
  b.add(new THREE.CylinderGeometry(.002,.002,.06,4),0xffffff,[.09,.53,.115],[0,0,-.4]);
  b.add(new THREE.CylinderGeometry(.04,.04,.008,24),0xfff6dd,[.11,.48,.128],[Math.PI/2-.15,0,.1]);
  b.add(gdStar(.022,.006),0xffc93a,[.11,.48,.134],[-.15,0,.1]);
  /* a few stars spilled at the foot */
  for(const [x,z,c] of[[.29,.07,0],[.24,.2,3],[-.27,.16,1],[-.12,.29,4],[.05,.3,2]]){b.add(gdStar(.038,.028),P[c],[x,.022,z],[Math.PI/2+(r()-.5)*.4,0,r()*6.3])}
  g.add(b.mesh({roughness:.5,emissive:0xffffff,emissiveIntensity:.06}));
  /* the glass jar (drawn after the stars) */
  const glass=new THREE.Mesh(latheG([[0,.004],[.19,.004],[.235,.025],[.25,.07],[.25,.42],[.236,.47],[.19,.52],[.14,.55],[.125,.585],[.125,.628]],40),
    new THREE.MeshStandardMaterial({color:0xd4efff,transparent:true,opacity:.17,roughness:.05,metalness:.1,side:THREE.DoubleSide,depthWrite:false}));glass.renderOrder=3;g.add(glass);
  const lip=new THREE.Mesh(new THREE.TorusGeometry(.128,.012,10,40),new THREE.MeshStandardMaterial({color:0xf0faff,transparent:true,opacity:.5,roughness:.05}));lip.rotation.x=Math.PI/2;lip.position.y=.628;g.add(lip);
  {const hl=new THREE.Mesh(new THREE.PlaneGeometry(.035,.3),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.35,depthWrite:false}));hl.position.set(-.11,.27,.225);hl.rotation.y=-.45;g.add(hl)}
  return g}
/* wall calendar: the page shows today's date (Taiwan time) and turns over by itself */
var wkCalPages=[];
function wkCalDraw(p){const t=tw(nowMs()),x=p.cv.getContext("2d"),w=384,h=384,WD=["日","一","二","三","四","五","六"],red=t.wd===0||t.wd===6||(t.mo===0&&t.d===1);p.key=dateKey(nowMs());
  x.fillStyle="#fffdf6";x.fillRect(0,0,w,h);x.fillStyle="#f4ecd9";for(let i=0;i<h;i+=24)x.fillRect(0,i,w,1);
  x.textAlign="center";x.textBaseline="middle";const F="ui-rounded,'Arial Rounded MT Bold','Noto Sans TC',system-ui,sans-serif";
  x.fillStyle="#4c9a3c";x.font="900 46px "+F;x.fillText((t.mo+1)+" 月",w/2,46);
  x.fillStyle=red?"#e9553f":"#3a3226";x.font="900 170px "+F;x.fillText(t.d,w/2,178);
  x.fillStyle=red?"#e9553f":"#6b5a44";x.font="800 42px "+F;x.fillText("星期"+WD[t.wd],w/2,296);
  /* a little turtle doodle and stars */
  x.save();x.translate(300,352);x.lineWidth=5;x.lineCap="round";x.strokeStyle="#58ad43";for(const lx of[-20,16]){x.beginPath();x.moveTo(lx,0);x.lineTo(lx-2,12);x.stroke()}
  x.fillStyle="#9ad37f";x.beginPath();x.ellipse(0,0,36,26,0,Math.PI,0);x.closePath();x.fill();x.stroke();x.fillStyle="#58ad43";x.beginPath();x.arc(0,-11,7,0,7);x.fill();
  x.fillStyle="#9ad37f";x.beginPath();x.arc(46,-9,12,0,7);x.fill();x.stroke();x.fillStyle="#1f3519";x.beginPath();x.arc(49,-12,3,0,7);x.fill();x.restore();
  const st=(cx,cy,r,c)=>{x.fillStyle=c;x.beginPath();for(let i=0;i<10;i++){const a=i/10*Math.PI*2-Math.PI/2,rr=i%2?r*.45:r;x.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr)}x.fill()};
  st(52,346,16,"#ffc93a");st(84,358,9,"#ff8fb1");st(330,90,10,"#7cc7f2");st(56,96,9,"#ffc93a");
  p.tx.needsUpdate=true;
  {const y=p.yc.getContext("2d");y.fillStyle="#e9664f";y.fillRect(0,0,256,64);y.fillStyle="#fff";y.textAlign="center";y.textBaseline="middle";y.font="900 44px "+F;y.fillText(t.y,128,35);p.yt.needsUpdate=true}}
function wkCalendar(){const g=new THREE.Group(),b=wkB();
  const p={cv:document.createElement("canvas"),yc:document.createElement("canvas")};p.cv.width=p.cv.height=384;p.yc.width=256;p.yc.height=64;
  p.tx=new THREE.CanvasTexture(p.cv);p.tx.encoding=THREE.sRGBEncoding;p.tx.anisotropy=4;p.yt=new THREE.CanvasTexture(p.yc);p.yt.encoding=THREE.sRGBEncoding;wkCalDraw(p);wkCalPages.push(p);if(wkCalPages.length>6)wkCalPages.shift();
  /* backing board, stacked pages, red header with the year, spiral rings, string and nail */
  b.add(RBox(.84,1.02,.035,.03),0xd9a874,[0,.51,0]);
  b.add(RBox(.76,.76,.02,.012),0xf1e9d6,[.006,.415,.022]);b.add(RBox(.76,.76,.02,.012),0xf8f2e2,[.003,.42,.03]);
  b.add(RBox(.84,.2,.05,.03),0xe9664f,[0,.9,.02]);
  for(let i=0;i<8;i++){const x=-.315+i*.09;b.add(new THREE.TorusGeometry(.03,.007,8,16),0xb7bcc4,[x,.8,.04],[0,Math.PI/2,0])}
  b.add(wkSph(.028,12,10),0xc9a46a,[0,1.24,-.005]);
  for(const s of[-1,1])b.add(new THREE.CylinderGeometry(.006,.006,.44,5),0x8a6a4a,[s*.16,1.05,.0],[0,0,s*.7]);
  g.add(b.mesh({roughness:.6,metalness:0}));
  const page=mk(new THREE.PlaneGeometry(.74,.74),new THREE.MeshStandardMaterial({map:p.tx,roughness:.85}),0,.42,.042);g.add(page);
  const yr=mk(new THREE.PlaneGeometry(.4,.1),new THREE.MeshStandardMaterial({map:p.yt,roughness:.7,transparent:true}),0,.915,.047);g.add(yr);
  return g}
setInterval(()=>{try{const k=dateKey(nowMs());wkCalPages.forEach(p=>{if(p.key!==k)wkCalDraw(p)})}catch(e){}},30000);
var WK_ITEMG={wk1228_seahorse:wkSeahorsePair};
function wk1228(){
  Object.assign(NEWM,{wk1228_jar:{h:.62,ry:.35,gen:wkWishJar},wk1228_calendar:{h:1.6,room:[8.05,3.3,WALLZ+.05],gen:wkCalendar}});
  Object.assign(FLOORD,{wk1228_jar:[0,.62]});
  const items=[
    {id:"wk1228_seahorse",kind:"buddy",name:"小海馬",days:4,price:16,isNew:1,d:"兩隻捲著尾巴的小海馬，站得直直的慢慢游，背上的小鰭一直搧呀搧。牠們是好朋友，不用照顧喔！"},
    {id:"wk1228_jar",kind:"deco",name:"許願星星瓶",days:2,price:7,isNew:1,d:"玻璃瓶裡裝滿五顏六色的幸運星，綁著粉紅色蝴蝶結。新的一年，許一個願望吧！"},
    {id:"wk1228_calendar",kind:"deco",roomDeco:1,name:"新年小月曆",days:2,price:8,isNew:1,d:"掛在房間牆上的小月曆，每天會自己翻到今天的日期。"},
    {id:"wk1228_confetti",kind:"wallpaper",name:"彩色紙花壁紙",days:3,price:16,isNew:1,d:"奶油色的牆上撒滿彩色紙花和小星星，像在開新年派對。想換回原本的牆也可以。"}];
  const at=SHOP.findIndex(x=>!x.xmas);SHOP.splice(at<0?0:at,0,...items);
}
wk1228();
''')

# ---------- 6. weekly announcement ----------
rep('''/* ================= Main loop ================= */''',
    '''NEWS.unshift({id:"news-weekly-2026-12-28",show(){
  const ims=["wk1228_seahorse","wk1228_jar","wk1228_calendar","wk1228_confetti"].map(k=>'<img src="'+thumb(k,160)+'" alt="">').join("");
  const v=openDialog('<div class="nrwrap" style="background:linear-gradient(180deg,#fff0d6,#fffaf2)"><div class="nrrow tk2">'+ims+'</div></div><h3>'+Z("本週新商品上架！")+"</h3><p>"+Z("新的一年要到了！星星商店來了新東西：會游泳的小海馬、許願星星瓶、新年小月曆，還有彩色紙花壁紙。")+'</p><div style="display:flex;justify-content:center"><button class="ybtn" id="newsGo">'+Z("去商店看看")+"</button></div>");
  v.querySelector("#newsGo").onclick=()=>{newsMark(this.id,true);closeSheet();shopCat="all";shopSel="wk1228_seahorse";openShop()}}});

/* ================= Main loop ================= */''')

# ---------- 7. zhuyin for new characters / words ----------
ZY_ADD = {"一年": "ㄧˋ ㄋㄧㄢˊ", "奶": "ㄋㄞˇ", "幸": "ㄒㄧㄥˋ", "捲": "ㄐㄩㄢˇ", "搧": "ㄕㄢ", "撒": "ㄙㄚˇ", "曆": "ㄌㄧˋ", "瓶": "ㄆㄧㄥˊ", "翻": "ㄈㄢ", "蝴": "ㄏㄨˊ", "蝶": "ㄉㄧㄝˊ", "許": "ㄒㄩˇ", "運": "ㄩㄣˋ"}
if ZY_ADD:
    add = "".join('"%s": "%s", ' % (k, v) for k, v in ZY_ADD.items())
    rep('const ZY = {', 'const ZY = {' + add)

open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
