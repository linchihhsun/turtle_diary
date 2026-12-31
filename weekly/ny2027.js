/* ================= Happy 2027: full-screen fireworks greeting, once per device, from 2027-01-01 00:00 (Taiwan) to the end of January ================= */
const NY27={key:"turtle-ny2027",t0:performance.now(),forced:/[?&]ny=1/.test(location.href)};
function ny27On(){const n=Date.now();return NY27.forced||(n>=Date.UTC(2026,11,31,16,0)&&n<Date.UTC(2027,0,31,16,0))}
function ny27Seen(){if(NY27.done)return true;if(NY27.forced)return false;try{return!!localStorage.getItem(NY27.key)}catch(e){return false}}
function ny27Check(){if(!ny27On()||ny27Seen()||document.getElementById("ny27")||document.visibilityState!=="visible")return;
  // right at opening it comes first; later (game already open at midnight) it waits until nothing else is on screen
  if(performance.now()-NY27.t0>6000&&(document.getElementById("veil")||VIS||(typeof arrange!=="undefined"&&arrange)))return;
  ny27Show()}
function ny27Show(){
  const el=document.createElement("div");el.id="ny27";el.setAttribute("role","dialog");el.setAttribute("aria-modal","true");
  const sp=S&&S.phase==="tank"&&SPECIES[S.species]?S.species:"map",nm=S&&S.name?S.name:"小烏龜";let pic="";try{pic=thumb("sp_"+sp,240)}catch(e){}
  el.innerHTML='<canvas aria-hidden="true"></canvas><div class="nyc">'+(pic?'<img src="'+pic+'" alt="">':"")+"<div><h2>"+Z("新年快樂！")+"</h2><p>"+Z(nm+"祝你 2027 年平安健康、天天開心！")+'</p><p class="nyn">'+Z("點一點天空，就能放煙火喔！")+'</p></div><button class="ybtn">'+Z("開始新的一年")+"</button></div>";
  document.body.appendChild(el);NY27.el=el;
  const cv=el.querySelector("canvas"),x=cv.getContext("2d"),calm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
  let W=0,H=0,D=1,P=[],R=[],alive=true,last=performance.now(),next=2.3,t=0,textAt=.15,booms=0;
  const COL=[[255,92,72],[255,196,64],[255,120,176],[96,188,255],[116,232,120],[190,140,255],[255,240,190]];
  const SPR=COL.map(c=>{const s=document.createElement("canvas");s.width=s.height=32;const q=s.getContext("2d"),g=q.createRadialGradient(16,16,0,16,16,16);g.addColorStop(0,"rgba(255,255,255,1)");g.addColorStop(.22,"rgba("+c+",.95)");g.addColorStop(.5,"rgba("+c+",.32)");g.addColorStop(1,"rgba("+c+",0)");q.fillStyle=g;q.fillRect(0,0,32,32);return s});
  const size=()=>{D=Math.min(1.5,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;x.setTransform(D,0,0,D,0,0)};size();
  const skyH=()=>Math.max(120,el.querySelector(".nyc").getBoundingClientRect().top);
  const dots=()=>{const c=document.createElement("canvas"),w=Math.min(W*.86,skyH()*2,820),h=w*.4;c.width=w;c.height=h;const q=c.getContext("2d");q.font="900 "+h*.98+"px 'Arial Rounded MT Bold','Noto Sans TC',system-ui,sans-serif";q.textAlign="center";q.textBaseline="middle";const m=q.measureText("2027").width;if(m>w){q.font="900 "+h*.98*w/m+"px 'Arial Rounded MT Bold','Noto Sans TC',system-ui,sans-serif"}q.fillText("2027",w/2,h/2);
    const d=q.getImageData(0,0,c.width,c.height).data,o=[],st=Math.max(6,w/74);for(let b=st/2;b<h;b+=st)for(let a=st/2;a<w;a+=st)if(d[((b|0)*c.width+(a|0))*4+3]>120)o.push([a-w/2,b-h/2,a/w]);return o};
  const boom=v=>{if(!ready())return;const n=SND.ctx.currentTime;if(n-booms<.09)return;booms=n;tone(150,n,.4,{to:42,sweep:.3,vol:.16*v});noiseHit(n,.5,{type:"lowpass",f:1500,fTo:200,vol:.13*v});for(let i=0;i<7;i++)noiseHit(n+.22+Math.random()*.6,.03,{type:"highpass",f:4200,vol:.03*v})};
  const burst=(bx,by,k)=>{const c=Math.floor(Math.random()*7),c2=Math.floor(Math.random()*7),kind=k==null?Math.floor(Math.random()*4):k,n=kind===2?64:kind===3?90:104,s=Math.min(W,H)*(.24+Math.random()*.14);
    for(let i=0;i<n;i++){const a=i/n*6.2832;let vx,vy;if(kind===2){vx=16*Math.pow(Math.sin(a),3)/17;vy=-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/17}else if(kind===3){const r=(i%2?.62:1)*(.96+Math.random()*.08);vx=Math.cos(a*2)*r;vy=Math.sin(a*2)*r}else{const r=Math.sqrt(Math.random())*(i%3?1:.55),b=Math.random()*6.2832;vx=Math.cos(b)*r;vy=Math.sin(b)*r}
      P.push({x:bx,y:by,vx:vx*s*2.3,vy:vy*s*2.3,a:0,m:1.5+Math.random()*.9,c:i%3?c:c2,r:3.2+Math.random()*2.6,w:i%4===0})}boom(.8)};
  const text=()=>{const o=dots(),cx=W/2,cy=skyH()*.5;o.forEach(([a,b,u])=>P.push({ox:cx,oy:cy,tx:cx+a,ty:cy+b,x:cx,y:cy,vx:0,vy:0,a:-Math.random()*.12,m:5.2+Math.random()*.7,c:Math.min(6,Math.floor(u*4))===0?0:Math.floor(u*4)===1?1:Math.floor(u*4)===2?3:2,r:Math.max(4.2,W/190),w:Math.random()<.3,T:1}));boom(1.1)};
  const rocket=(tx,ty,k)=>R.push({x:tx+(Math.random()-.5)*60,y:H+10,tx,ty,a:0,d:.62+Math.random()*.25,k,c:Math.floor(Math.random()*7)});
  const draw=()=>{x.globalCompositeOperation="destination-out";x.fillStyle="rgba(0,0,0,.24)";x.fillRect(0,0,W,H);x.globalCompositeOperation="lighter"};
  const frame=now=>{if(!alive)return;const dt=Math.min(.05,(now-last)/1000);last=now;t+=dt;draw();
    if(textAt!=null&&t>textAt){textAt=null;rocket(W/2,skyH()*.5,"text");setTimeout(()=>{if(alive)textAt=t+.1},11000)}
    if(t>next&&P.length<1500){const h=skyH();rocket(W*(.1+.8*Math.random()),h*(.14+.55*Math.random()));next=t+(Math.random()<.35?.22:.55+Math.random()*.9)}
    R=R.filter(r=>{r.a+=dt/r.d;const e=1-Math.pow(1-Math.min(1,r.a),2),sx=(r.x+(r.tx-r.x)*e),sy=H+10+(r.ty-H-10)*e;x.globalAlpha=.9;x.drawImage(SPR[1],sx-6,sy-6,12,12);if(r.a>=1){r.k==="text"?text():burst(r.tx,r.ty,r.k);return false}return true});
    P=P.filter(p=>{p.a+=dt;if(p.a<0)return true;if(p.a>p.m)return false;let f=1-p.a/p.m;
      if(p.T){const e=1-Math.pow(1-Math.min(1,p.a/.75),3);if(p.a<3.6){p.x=p.ox+(p.tx-p.ox)*e;p.y=p.oy+(p.ty-p.oy)*e;f=1}else{p.vy+=60*dt;p.y+=p.vy*dt;f=Math.max(0,1-(p.a-3.6)/(p.m-3.6))}}
      else{const q=Math.exp(-2.5*dt);p.vx*=q;p.vy=p.vy*q+46*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;f=Math.pow(f,.7)}
      if(p.w)f*=.55+.45*Math.sin(now*.02+p.r*40);const r=p.r*(p.T?1.5:1.9);x.globalAlpha=Math.max(0,f)*(p.T?.7:1);x.drawImage(SPR[p.c],p.x-r,p.y-r,r*2,r*2);return true});
    x.globalAlpha=1;requestAnimationFrame(frame)};
  const onR=()=>{size();if(calm)still()};addEventListener("resize",onR);
  const still=()=>{const o=dots();o.forEach(([a,b,u])=>{const r=W/130;x.drawImage(SPR[[0,1,3,2][Math.min(3,Math.floor(u*4))]],W/2+a-r,skyH()*.5+b-r,r*2,r*2)})};
  if(calm)still();else requestAnimationFrame(frame);
  cv.addEventListener("pointerdown",e=>{e.preventDefault();sndInit();if(!calm&&P.length<2200)burst(e.clientX,e.clientY)});
  const close=()=>{if(!alive)return;alive=false;NY27.done=true;NY27.el=null;try{localStorage.setItem(NY27.key,"1")}catch(e){}removeEventListener("resize",onR);removeEventListener("keydown",esc_,true);el.classList.add("out");setTimeout(()=>el.remove(),420)};
  const esc_=e=>{if(e.key==="Escape"){e.stopPropagation();close()}};addEventListener("keydown",esc_,true);
  const bt=el.querySelector("button");bt.onclick=()=>{sfx("chime");close()};setTimeout(()=>{try{el.tabIndex=-1;el.focus({preventScroll:true})}catch(e){}},300)}
setTimeout(ny27Check,500);setInterval(ny27Check,1000);

