/* ================= Lunar New Year 2027, year of the sheep (seasonal; same switchboard as Christmas) ================= */
const CNY_T={
  girl:{curt:["#e0524a","rgba(255,217,128,.85)","#c93d3a","dots"],rug:["#d8453f","#fdeec8","#f2b63c","#fdeec8","#e8746a","#fdeec8"],blanket:["#e0524a","#f6c65a","#fdf3e3"]},
  boy:{curt:["#c63a34","rgba(255,211,107,.8)","#a82d2a","stripes"],rug:["#b8322d","#fdeec8","#f0b43a","#fdeec8","#d8453f","#fdeec8"],blanket:["#b8322d","#f0b43a","#fdeec8"]},
  woman:{curt:["#b9463c","rgba(255,226,170,.28)","#9c362f","linen"],rug:["#a8433a","#f3e4c8","#d3a24c","#f3e4c8","#c96a58","#f3e4c8"],blanket:["#f3ece2","#b9463c","#d3a24c"]},
  man:{curt:["#7c2f2c","rgba(255,216,150,.16)","#672523","linen"],rug:["#7a2e2a","#e2d4b8","#b98a3e","#e2d4b8","#59656b","#e2d4b8"],blanket:["#5e2623","#7a2e2a","#c79a4c"]}
};
const CNY_FONT="'Kaiti TC','BiauKai','DFKai-SB','STKaiti','Noto Sans TC',serif";
/* fluffy little sheep: wool from many soft puffs, curled horns, scarf and bell (one mesh) */
function cnySheep(o){o=o||{};const b=wkB(),wool=o.wool||0xfff6e4,wool2=o.wool2||0xf6e6c8,face=0xf3cfa8,horn=0xd9a14e,horn2=0xb97f36,leg=0x8a644a,red=o.scarf||0xe0382f;
  b.add(wkSph(.27,20,14),wool2,[0,.42,0],0,[1,.84,1.2]);
  const n=o.lo?52:84;for(let i=0;i<n;i++){const y=1-2*(i+.5)/n,r=Math.sqrt(1-y*y),a=i*2.39996,k=.082+.022*((i*7)%5)/4;b.add(wkSph(k,o.lo?8:12,o.lo?6:9),i%4?wool:wool2,[Math.cos(a)*r*.25,.42+y*.21,Math.sin(a)*r*.31])}
  b.add(wkSph(.08,12,9),wool,[0,.47,-.36]);
  for(const sx of[-1,1])for(const z of[-.17,.17]){b.add(new THREE.CylinderGeometry(.042,.036,.24,12),leg,[sx*.13,.13,z]);b.add(wkSph(.046,12,8),0x4d3527,[sx*.13,.03,z+.008],0,[1,.68,1.15])}
  const hy=.64,hz=.34;
  b.add(wkSph(.15,28,20),face,[0,hy,hz],[.16,0,0],[.92,1.06,.92]);b.add(wkSph(.09,20,14),0xfbe3c6,[0,hy-.065,hz+.092],0,[1.05,.74,.72]);
  for(let i=0;i<15;i++){const a=i/15*6.283,q=i%3;b.add(wkSph(.052+.01*q,12,9),i%4?wool:wool2,[Math.sin(a)*.098,hy+.128+.018*Math.cos(a*2),hz-.03+Math.cos(a)*.075])}
  b.add(wkSph(.075,14,10),wool,[0,hy+.17,hz-.03]);b.add(wkSph(.045,12,9),wool,[.02,hy+.135,hz+.09]);
  for(const s of[-1,1]){
    b.add(wkSph(.07,16,10),face,[s*.185,hy+.012,hz-.03],[0,0,s*-.42],[1.12,.44,.55]);b.add(wkSph(.05,14,9),0xffb4ae,[s*.19,hy+.008,hz-.004],[0,0,s*-.42],[1,.34,.4]);
    b.add(wkSph(.0235,16,12),0x231a16,[s*.062,hy+.018,hz+.125],0,[1,1.2,.6]);b.add(wkSph(.0085,8,6),0xffffff,[s*.062+.007,hy+.029,hz+.139]);b.add(wkSph(.0045,6,5),0xffffff,[s*.062-.007,hy+.008,hz+.139]);
    b.add(wkSph(.024,12,8),0xff9d9d,[s*.1,hy-.038,hz+.105],[0,s*.6,0],[1,.6,.4]);b.add(wkSph(.0075,8,6),0xc06a5c,[s*.018,hy-.047,hz+.158]);
    for(let i=0;i<17;i++){const t=i/16,a=1.7-t*5.6,r=.1*(1-.5*t);b.add(wkSph(.036*(1-.62*t),10,8),i%3?horn:horn2,[s*(.125+.075*t),hy+.075+Math.sin(a)*r,hz-.075-Math.cos(a)*r])}}
  b.add(new THREE.TorusGeometry(.024,.0048,6,14,Math.PI),0x7a4438,[0,hy-.072,hz+.157],[-.25,0,Math.PI]);
  for(let i=0;i<22;i++){const a=i/22*6.283;b.add(wkSph(.034,10,7),i%2?red:0xf25a48,[Math.sin(a)*.128,.522-Math.cos(a)*.03,hz-.03+Math.cos(a)*.105],[0,a,0],[.75,.9,.75])}
  b.add(wkSph(.042,16,12),0xffcf4a,[0,.462,hz+.09]);b.add(new THREE.TorusGeometry(.0425,.006,6,20),0xe0a52a,[0,.462,hz+.09],[Math.PI/2,0,0]);b.add(wkSph(.0095,8,6),0x6b4413,[0,.44,hz+.124]);
  return b.mesh({roughness:.86})}
/* round silk lantern with ribs, gold caps, tassel and a 福 */
const cnyLan=[];
function cnyLantern(r,o){o=o||{};const g=new THREE.Group(),b=wkB(),t=wkB(),S1=new THREE.SphereGeometry(r,60,22),A=S1.attributes.position;
  for(let i=0;i<A.count;i++){const x=A.getX(i),y=A.getY(i),z=A.getZ(i),a=Math.atan2(z,x),k=1-.035*Math.pow(Math.abs(Math.cos(a*6)),8)*Math.sqrt(Math.max(0,1-y*y/r/r));A.setXYZ(i,x*k,y*.84,z*k)}S1.computeVertexNormals();
  b.add(S1,v=>{const a=Math.atan2(v.z,v.x),e=Math.abs(v.y)/r;return Math.abs(Math.cos(a*6))>.985&&e<.8?0xf6b93c:e>.68?0xb8221f:e>.4?0xd42c26:0xe8402f});
  const body=b.mesh({roughness:.5,emissive:0xff3a18,emissiveIntensity:.1});g.add(body);cnyLan.push(body.material);
  for(const s of[-1,1]){t.add(new THREE.CylinderGeometry(r*.4,r*.46,r*.13,28),0xf0b63a,[0,s*r*.82,0],s<0?[Math.PI,0,0]:0);t.add(new THREE.TorusGeometry(r*.44,r*.035,8,28),0xffdb7a,[0,s*r*.78,0],[Math.PI/2,0,0])}
  t.add(new THREE.CylinderGeometry(r*.018,r*.018,o.cord||.5,6),0xc23a2c,[0,r*.86+(o.cord||.5)/2,0]);
  t.add(wkSph(r*.09,12,9),0xffcf4a,[0,-r*1.0,0]);t.add(new THREE.CylinderGeometry(r*.11,r*.13,r*.14,14),0xe0382f,[0,-r*1.14,0]);
  for(let i=0;i<14;i++){const a=i/14*6.283,q=i%2?.6:1;t.add(new THREE.CylinderGeometry(r*.017,r*.012,r*.72,5),i%3?0xd8332b:0xf6b93c,[Math.sin(a)*r*.09*q,-r*1.54,Math.cos(a)*r*.09*q],[Math.cos(a)*.05,0,-Math.sin(a)*.05])}
  g.add(t.mesh({metalness:.12,roughness:.45}));
  if(o.ch!==""){const tx=cvTex(256,256,(x,w,h)=>{x.clearRect(0,0,w,h);x.strokeStyle="#ffd368";x.lineWidth=9;x.beginPath();x.arc(128,128,112,0,7);x.stroke();x.fillStyle="#ffdf8c";x.font="900 150px "+CNY_FONT;x.textAlign="center";x.textBaseline="middle";x.fillText(o.ch||"福",128,136)});
    const m=new THREE.Mesh(new THREE.CircleGeometry(r*.5,32),new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.5,emissive:0xffffff,emissiveMap:tx,emissiveIntensity:.25,depthWrite:false}));
    const P=m.geometry.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i);P.setZ(i,Math.sqrt(Math.max(0,1-x*x/r/r-y*y/(r*r*.7)))*r*1.015)}m.geometry.computeVertexNormals();g.add(m)}
  return g}
function cnyPaper(x,w,h,m){const q=x.createLinearGradient(0,0,w,h);q.addColorStop(0,"#e2352c");q.addColorStop(.5,"#d02a25");q.addColorStop(1,"#bf211f");x.fillStyle=q;x.fillRect(0,0,w,h);
  let s=9;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<w*h/900;i++){x.fillStyle=i%3?"rgba(255,214,120,.55)":"rgba(255,236,180,.7)";const a=r()*w,b=r()*h,k=1+r()*2.6;x.fillRect(a,b,k,k)}
  x.strokeStyle="#f7c95c";x.lineWidth=m*.32;x.strokeRect(m*.62,m*.62,w-m*1.24,h-m*1.24);x.lineWidth=m*.1;x.strokeRect(m*1.05,m*1.05,w-m*2.1,h-m*2.1)}
function cnyChar(x,c,px,py,sz){x.font="900 "+sz+"px "+CNY_FONT;x.textAlign="center";x.textBaseline="middle";x.fillStyle="rgba(96,10,8,.55)";x.fillText(c,px+sz*.03,py+sz*.04);const g=x.createLinearGradient(0,py-sz/2,0,py+sz/2);g.addColorStop(0,"#fff0b8");g.addColorStop(.55,"#ffd76a");g.addColorStop(1,"#f0ac34");x.fillStyle=g;x.fillText(c,px,py)}
function cnyScroll(txt,w,h,horiz){const g=new THREE.Group(),n=txt.length,W=horiz?1024:220,H=horiz?Math.round(1024*h/w):Math.round(220*h/w);
  const tx=cvTex(W,H,(x,a,b)=>{cnyPaper(x,a,b,horiz?26:20);for(let i=0;i<n;i++)horiz?cnyChar(x,txt[i],a*(.12+.76*(i+.5)/n),b*.53,b*.6):cnyChar(x,txt[i],a/2,b*(.04+.92*(i+.5)/n)+4,Math.min(a*.66,b*.92/n*.94))});
  const geo=new THREE.PlaneGeometry(w,h,horiz?16:1,horiz?1:16),P=geo.attributes.position;for(let i=0;i<P.count;i++)P.setZ(i,(horiz?Math.cos(P.getX(i)/w*Math.PI):Math.sin(P.getY(i)/h*Math.PI*2))*.012);geo.computeVertexNormals();
  g.add(new THREE.Mesh(geo,new THREE.MeshStandardMaterial({map:tx,roughness:.7,side:THREE.DoubleSide})));
  const b=wkB(),L=(horiz?h:w)+.14;for(const s of[-1,1]){const p=horiz?[s*w/2,0,.01]:[0,s*h/2,.01],r=horiz?0:[0,0,Math.PI/2];b.add(new THREE.CylinderGeometry(.032,.032,L,14),0x7a3b22,p,r);for(const e of[-1,1])b.add(wkSph(.047,14,10),0xf2bb45,horiz?[s*w/2,e*L/2,.01]:[e*L/2,s*h/2,.01])}
  if(!horiz)for(const e of[-1,1])b.add(new THREE.CylinderGeometry(.008,.008,Math.hypot(w*.4,.3),6),0xc23a2c,[e*w*.2,h/2+.16,.01],[0,0,e*Math.atan2(w*.4,.3)]);
  g.add(b.mesh({roughness:.5}));return g}
/* paper-cut window flower: a sheep inside a lacy red ring */
function cnyCut(flip){const tx=cvTex(512,512,(x,w,h)=>{x.translate(256,256);if(flip)x.scale(-1,1);const R="#dd2f28";x.fillStyle=R;x.strokeStyle=R;
    for(let i=0;i<24;i++){const a=i/24*6.283;x.beginPath();x.arc(Math.cos(a)*214,Math.sin(a)*214,31,0,7);x.fill()}x.beginPath();x.arc(0,0,216,0,7);x.fill();
    x.globalCompositeOperation="destination-out";for(let i=0;i<24;i++){const a=i/24*6.283;x.beginPath();x.arc(Math.cos(a)*221,Math.sin(a)*221,12,0,7);x.fill()}for(let i=0;i<36;i++){const a=(i+.5)/36*6.283;x.save();x.rotate(a);x.beginPath();x.ellipse(188,0,10,5,0,0,7);x.fill();x.restore()}x.beginPath();x.arc(0,0,168,0,7);x.fill();
    x.globalCompositeOperation="source-over";x.lineWidth=11;x.lineCap="round";
    x.beginPath();x.moveTo(-160,108);x.quadraticCurveTo(0,66,160,108);x.lineTo(124,130);x.quadraticCurveTo(0,176,-124,130);x.closePath();x.fill();
    for(const [a,b,r] of[[-62,6,44],[-26,-26,44],[20,-22,42],[44,14,40],[-60,42,38],[-14,46,44],[30,44,38],[-10,8,52]]){x.beginPath();x.arc(a,b,r,0,7);x.fill()}
    for(const l of[-56,-26,14,42])x.fillRect(l-8,60,16,58);
    x.beginPath();x.ellipse(88,-34,33,42,.35,0,7);x.fill();x.beginPath();x.ellipse(52,-40,28,11,-.45,0,7);x.fill();
    x.lineWidth=13;x.beginPath();for(let i=0;i<=40;i++){const t=i/40,a=-.6-t*5.6,r=38*(1-.62*t),px=70+Math.cos(a)*r-8,py=-72+Math.sin(a)*r;i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke();
    for(const [a,b] of[[-112,-66],[-30,-118],[118,-104],[126,34]]){for(let k=0;k<5;k++){const q=k/5*6.283;x.beginPath();x.arc(a+Math.cos(q)*13,b+Math.sin(q)*13,10,0,7);x.fill()}}
    x.globalCompositeOperation="destination-out";for(const [a,b] of[[-112,-66],[-30,-118],[118,-104],[126,34]]){x.beginPath();x.arc(a,b,6,0,7);x.fill()}
    x.beginPath();x.arc(97,-42,6,0,7);x.fill();x.lineWidth=6;for(const [a,b,r] of[[-60,8,22],[-16,-8,24],[24,14,20],[-34,44,18]]){x.beginPath();x.arc(a,b,r,.4,5);x.stroke();x.beginPath();x.arc(a+3,b,r*.42,.4,5);x.stroke()}
    for(let i=-2;i<3;i++){x.beginPath();x.ellipse(i*46,118+Math.abs(i)*-3,13,5,0,0,7);x.fill()}});
  const m=new THREE.Mesh(new THREE.CircleGeometry(.62,48),new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.8,side:THREE.DoubleSide,depthWrite:false}));m.renderOrder=2;return m}
/* lucky kumquat tree hung with red envelopes */
function cnyTree(){const g=new THREE.Group(),b=wkB();let sd=11;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const pot=latheG([[0,0],[.3,0],[.34,.03],[.46,.3],[.47,.44],[.42,.6],[.47,.63],[.47,.7],[.4,.7],[.39,.62],[0,.62]],44);b.add(pot,v=>v.y>.6?0xf2bb45:v.y>.27&&v.y<.31||v.y<.035?0xf2bb45:0xcf2f2a);
  b.add(new THREE.CylinderGeometry(.38,.38,.03,28),0x6b4a33,[0,.62,0]);
  b.add(tubeG([[0,.6,0],[.03,.85,.02],[-.03,1.05,0],[.01,1.3,.01]],.06,16,10,.04),0x8a5f3c);
  for(let i=0;i<6;i++){const a=i/6*6.283;b.add(tubeG([[0,1.02,0],[Math.cos(a)*.16,1.22,Math.sin(a)*.16],[Math.cos(a)*.34,1.42+.1*(i%2),Math.sin(a)*.34]],.022,8,6,.01),0x8a5f3c)}
  const leaf=new THREE.SphereGeometry(1,8,6);const N=230;
  for(let i=0;i<N;i++){const y=1-2*(i+.5)/N,r=Math.sqrt(1-y*y),a=i*2.39996,k=.9+.14*rn(),taper=1-.24*y,px=Math.cos(a)*r*.52*k*taper,pz=Math.sin(a)*r*.52*k*taper,py=1.62+y*.62*k;b.add(leaf,[0x3f8f45,0x55a850,0x2f7a3c,0x6cba5c][i%4],[px,py,pz],[rn()*1.2-.6,-a,rn()*1.4-.7],[.1,.022,.052])}
  b.add(wkSph(.45,20,14),0x2f7038,[0,1.6,0],0,[1,1.2,1]);
  for(let i=0;i<44;i++){const y=1-2*(i+.5)/44,r=Math.sqrt(1-y*y),a=i*2.39996+1,t=1-.24*y;const p=[Math.cos(a)*r*.56*t,1.6+y*.6,Math.sin(a)*r*.56*t];b.add(wkSph(.062+.012*(i%3),14,10),i%3?0xff9a1f:0xffb02e,p,0,[1,.94,1]);b.add(wkSph(.012,6,5),0x4d8f3c,[p[0],p[1]+.062,p[2]])}
  for(let i=0;i<7;i++){const a=i/7*6.283+.3,y=1.36+.3*(i%3),r=.67-.1*(i%3),p=[Math.sin(a)*r,y,Math.cos(a)*r];b.add(RBox(.13,.2,.014,.006),0xdf3029,p,[0,a,.08*(i%2?1:-1)]);b.add(RBox(.133,.05,.017,.006),0xf25a48,[p[0],p[1]+.074,p[2]],[0,a,.08*(i%2?1:-1)]);b.add(wkSph(.026,12,8),0xffd15a,[p[0]+Math.sin(a)*.008,p[1]+.045,p[2]+Math.cos(a)*.008],[0,a,0],[1,1,.35]);b.add(new THREE.CylinderGeometry(.004,.004,.14,5),0xffd15a,[p[0],p[1]+.16,p[2]])}
  for(let i=0;i<18;i++){const a=i/18*6.283;b.add(wkSph(.034,10,7),i%2?0xffcf4a:0xf2b03a,[Math.sin(a)*.475,.45,Math.cos(a)*.475])}
  g.add(b.mesh({roughness:.6}));
  {const tx=cvTex(256,256,(x)=>{x.clearRect(0,0,256,256);x.translate(128,128);x.rotate(Math.PI/4);x.fillStyle="#ffd15a";x.fillRect(-84,-84,168,168);x.fillStyle="#d22b26";x.fillRect(-74,-74,148,148);x.rotate(-Math.PI/4);cnyChar(x,"福",0,6,112)});
   const m=new THREE.Mesh(new THREE.PlaneGeometry(.4,.4),new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.6}));m.position.set(-.1,.3,.478);m.rotation.y=-.2;g.add(m)}
  return g}
/* fireworks outside the window after dark */
const FW={n:6,k:110,b:[],next:0};
function cnyFireInit(){const N=FW.n*FW.k,g=new THREE.BufferGeometry();FW.p=new Float32Array(N*3).fill(-99);FW.c=new Float32Array(N*3);FW.v=new Float32Array(N*3);
  g.setAttribute("position",new THREE.BufferAttribute(FW.p,3));g.setAttribute("color",new THREE.BufferAttribute(FW.c,3));
  const tx=cvTex(64,64,(x)=>{const q=x.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,"rgba(255,255,255,1)");q.addColorStop(.25,"rgba(255,255,255,.85)");q.addColorStop(1,"rgba(255,255,255,0)");x.fillStyle=q;x.fillRect(0,0,64,64)});
  FW.m=new THREE.Points(g,new THREE.PointsMaterial({size:.24,map:tx,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,sizeAttenuation:true}));FW.m.frustumCulled=false;FW.m.visible=false;FW.m.position.z=WALLZ-1.12;ROOM.add(FW.m);for(let i=0;i<FW.n;i++)FW.b.push({t:9})}
const FW_COL=[[1,.1,.05],[1,.55,.06],[1,.16,.42],[.1,.5,1],[.2,1,.18],[1,.75,.25]];
function cnyFire(dt,on,now){if(!FW.m)return;const live=FW.b.some(b=>b.t<2.6);FW.m.visible=on||live;if(!FW.m.visible)return;
  if(on&&now>FW.next){const i=FW.b.findIndex(b=>b.t>=2.6);if(i>=0){const b=FW.b[i];b.t=-.7;b.x=-3+Math.random()*6;b.y=4.65+Math.random()*.85;b.s=.75+Math.random()*.5;b.c=FW_COL[Math.floor(Math.random()*6)];b.c2=FW_COL[Math.floor(Math.random()*6)];b.heart=Math.random()<.25;
      for(let k=0;k<FW.k;k++){const o=(i*FW.k+k)*3;let vx,vy;if(b.heart){const a=k/FW.k*6.283;vx=16*Math.pow(Math.sin(a),3)/17;vy=(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/17}else{const a=k*2.39996,z=1-2*(k+.5)/FW.k,r=Math.sqrt(1-z*z),q=k%3?1:.55;vx=Math.cos(a)*r*q;vy=Math.sin(a)*r*q}FW.v[o]=vx*b.s;FW.v[o+1]=vy*b.s}}
    FW.next=now+(Math.random()<.3?.35:1.6+Math.random()*3)}
  FW.b.forEach((b,i)=>{if(b.t>=2.6)return;b.t+=dt;for(let k=0;k<FW.k;k++){const o=(i*FW.k+k)*3;let f,x,y;
      if(b.t<0){const u=1+b.t/.7,back=k<10?k*.045:9;x=b.x;y=back>8?-99:2.6+(b.y-2.6)*(1-Math.pow(1-u,2))-back;f=k<10?(1-k/10)*.7:0}
      else{const e=1-Math.exp(-b.t*2.6);x=b.x+FW.v[o]*e;y=b.y+FW.v[o+1]*e-b.t*b.t*.09;f=Math.max(0,1-b.t/2.4);f*=b.t>1?(.6+.4*Math.sin(b.t*30+k)):1}
      const c=k%3?b.c:b.c2;FW.p[o]=x;FW.p[o+1]=y;FW.p[o+2]=0;FW.c[o]=c[0]*f;FW.c[o+1]=c[1]*f;FW.c[o+2]=c[2]*f}});
  FW.m.geometry.attributes.position.needsUpdate=true;FW.m.geometry.attributes.color.needsUpdate=true}
const cnySway=[],cnyFlock=[];
function addCny(){const put=(o,x,y,z,s)=>{o.position.set(x,y,z);if(s)o.scale.setScalar(s);o.traverse(q=>{if(q.isMesh&&!q.material.transparent)q.castShadow=true});ROOM.add(o);return o};
  // lanterns hang from the ceiling line on both sides of the window (pivot at the top of the cord)
  [[-3.3,.4,1.05],[3.3,.4,1.05],[-7.9,.42,.9],[8.9,.42,.9]].forEach(([x,r,c],i)=>{const pv=new THREE.Group(),l=cnyLantern(r,{cord:c,ch:["福","春","羊","吉"][i]});l.position.y=-(r*.86+c);pv.add(l);put(pv,x,WIN.t+1.25,WALLZ+.95);cnySway.push([pv,i*1.7])});
  put(cnyScroll("羊來福到家家樂",.66,3.5),-(WIN.r+.62),3.55,WALLZ+.8);put(cnyScroll("龜壽年豐歲歲安",.66,3.5),WIN.r+.62,3.55,WALLZ+.8);
  put(cnyScroll("三羊開泰",2.9,.62,true),0,WIN.t+.12,WALLZ+.42);
  put(cnyCut(false),-2.35,4.75,WALLZ+.06);put(cnyCut(true),2.35,4.75,WALLZ+.06);
  const sh=put(cnySheep(),3.62,FLOORY,1.75,1.25);sh.rotation.y=-.35;
  if(plantSill){const m=cnySheep({lo:1});m.scale.setScalar(.85);m.position.set(1.0,0,.12);m.rotation.y=.5;m.traverse(q=>{if(q.isMesh)q.castShadow=true});plantSill.add(m)}
  cnyFireInit()}
function cnyOutside(G){[[.3,3.12,-1.05,.95,.45,0xe0382f],[1.15,3.3,-1.2,.8,-.5,0xf2a42c],[1.95,3.18,-1.12,.66,-.75,0x3f8fd0]].forEach(([x,y,z,s,r,c],i)=>{const m=cnySheep({lo:1,scarf:c});m.scale.setScalar(s);m.position.set(x,WIN.b+y,WALLZ+z);m.rotation.y=r;G.add(m);cnyFlock.push({m,y:WIN.b+y,r,p:i*2.1})})}
function cnyTick(tw2,dt,wet,night,lampK){const on=night||lampK>0;
  cnyLan.forEach((m,i)=>{m.emissiveIntensity+=((on?.62+.06*Math.sin(tw2*2+i):.1)-m.emissiveIntensity)*.06});
  cnySway.forEach(([o,p])=>{o.rotation.z=.035*Math.sin(tw2*.9+p);o.rotation.x=.02*Math.sin(tw2*.7+p)});
  cnyFlock.forEach((f,i)=>{const c=(tw2+f.p*1.6)%7,j=c<1.4?Math.abs(Math.sin(c/1.4*Math.PI*2)):0;f.m.position.y=f.y+j*.16;f.m.rotation.y=f.r+.18*Math.sin(tw2*.35+f.p);f.m.rotation.z=j*.05*(i%2?1:-1)});
  cnyFire(Math.min(.05,dt||.016),night&&!wet,tw2)}
function cnyNewsImg(){try{NEWM.cny_pic={h:1.3,gen(){const g=new THREE.Group(),a=cnySheep(),t=cnyTree(),l=cnyLantern(.34,{cord:.12}),l2=cnyLantern(.34,{cord:.12,ch:"春"});a.position.set(0,0,.5);a.rotation.y=.4;a.scale.setScalar(1.9);t.position.set(.95,0,-.45);t.scale.setScalar(.8);l.position.set(-.8,1.3,.1);l2.position.set(-.2,1.75,-.4);g.add(a,t,l,l2);return g}};return thumb("cny_pic",560)}catch(e){return""}}
