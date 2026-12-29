/* ---- Lunar New Year music: two public-domain folk tunes + original pentatonic tunes, on a plucked zither with drum, gong and small cymbals ---- */
const CSONG={
  newyear:{bpb:3,n:"60:.5 60:.5 60:1 55:1 64:.5 64:.5 64:1 60:1 60:.5 64:.5 67:1 67:1 65:.5 64:.5 62:2 62:.5 64:.5 65:1 65:1 64:.5 62:.5 64:1 60:1 60:.5 64:.5 62:1 55:1 59:.5 62:.5 60:2"},
  jasmine:{bpb:4,n:"64:1 64:.5 67:.5 69:.5 72:.5 72:.5 69:.5 67:1 67:.5 69:.5 67:2 64:1 64:.5 67:.5 69:.5 72:.5 72:.5 69:.5 67:1 67:.5 69:.5 67:2 67:1 67:1 67:1 64:.5 67:.5 69:1 69:1 67:2 64:1 62:.5 64:.5 67:1 64:.5 62:.5 60:1 60:.5 62:.5 60:2 64:.5 62:.5 60:.5 64:.5 62:1.5 64:.5 67:1 69:.5 72:.5 67:2 62:1 64:.5 67:.5 62:.5 64:.5 60:.5 57:.5 55:2 57:1 60:1 62:1.5 64:.5 60:.5 62:.5 60:.5 57:.5 55:4"},
  dragon:{bpb:4,c:"C C Am G C F G C Am Am F C F G C C",n:"67:.5 69:.5 72:1 72:.5 69:.5 67:1 64:.5 67:.5 69:1 67:2 69:.5 72:.5 74:1 72:.5 69:.5 64:1 67:.5 64:.5 62:3 67:.5 69:.5 72:1 72:.5 74:.5 76:1 74:.5 72:.5 69:1 72:2 74:1 67:.5 69:.5 74:.5 72:.5 69:.5 67:.5 72:3 r:1 76:1 76:.5 74:.5 72:1 69:1 72:.5 74:.5 72:.5 69:.5 64:2 69:1 69:.5 67:.5 69:.5 72:.5 74:1 76:.5 74:.5 72:.5 74:.5 67:2 69:.5 72:.5 69:.5 67:.5 69:1 72:1 74:.5 76:.5 74:.5 72:.5 69:.5 67:.5 62:1 64:.5 67:.5 69:.5 72:.5 76:.5 74:.5 72:.5 69:.5 72:3 r:1"},
  lamb:{bpb:4,c:"C C F G C Am G C C F C G C F G C",n:"64:.5 64:.5 67:1 64:.5 64:.5 67:1 69:.5 67:.5 64:.5 62:.5 60:2 69:.5 69:.5 72:1 69:.5 67:.5 69:1 62:.5 64:.5 67:1 62:2 64:.5 64:.5 67:1 64:.5 67:.5 72:1 72:.5 69:.5 67:.5 64:.5 69:2 67:.5 69:.5 67:.5 64:.5 62:1 67:1 60:3 r:1 72:1 67:.5 69:.5 72:1 67:1 69:.5 72:.5 69:.5 67:.5 69:2 67:.5 64:.5 67:.5 69:.5 72:1 64:1 62:.5 64:.5 67:.5 64:.5 62:2 64:.5 64:.5 67:1 69:.5 69:.5 72:1 74:.5 72:.5 69:.5 72:.5 69:2 67:.5 69:.5 74:.5 72:.5 69:.5 67:.5 62:1 60:3 r:1"},
  lantern:{bpb:3,c:"C Am F G C Am G C F C Am G C F G C",n:"64:1 67:1 69:1 72:2 69:1 69:1 67:1 69:1 67:3 64:1 67:1 72:1 76:2 72:1 74:1 72:.5 69:.5 67:1 72:3 69:1 72:1 69:1 67:2 64:1 69:1 64:1 60:1 62:3 64:1 67:1 72:1 74:1 72:1 69:1 67:1 69:.5 67:.5 62:1 60:3"},
  reunion:{bpb:4,c:"C Am F G C Am G C F C C Am F G C C",n:"67:1.5 64:.5 67:1 72:1 69:3 67:1 69:1.5 72:.5 69:1 67:1 62:3 r:1 64:1.5 67:.5 72:1 74:1 76:2 74:1 72:1 74:1 72:.5 69:.5 67:2 72:3 r:1 69:1 72:1 69:2 67:1 69:.5 67:.5 64:2 64:1 67:1 72:2 69:2 64:2 69:1.5 67:.5 69:1 72:1 74:2 67:1 69:1 72:4 r:4"}
};
const CSETS=[
  {day:[["newyear",116],["dragon",126],["lamb",112]],night:[["jasmine",66],["reunion",72]]},
  {day:[["lamb",112],["jasmine",84],["newyear",116]],night:[["lantern",84],["reunion",72]]},
  {day:[["dragon",126],["lantern",108],["newyear",116]],night:[["reunion",72],["jasmine",66]]}
];
function cSong(k){if(!XSONG["c_"+k])XSONG["c_"+k]=CSONG[k];return xSong("c_"+k)}
function zither(midi,t,vel,len){const c=SND.ctx,f=mtof(midi),L=len||1.3,g=c.createGain(),lp=c.createBiquadFilter();lp.type="lowpass";lp.frequency.setValueAtTime(Math.min(9000,f*9),t);lp.frequency.exponentialRampToValueAtTime(Math.max(500,f*1.6),t+.5);
  g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(vel,t+.004);g.gain.exponentialRampToValueAtTime(vel*.35,t+.16);g.gain.exponentialRampToValueAtTime(.0001,t+L);lp.connect(g);g.connect(SND.mus);
  [["triangle",1,1],["sawtooth",1.002,.22],["sine",2,.3]].forEach(([ty,m,v])=>{const o=c.createOscillator(),q=c.createGain();o.type=ty;o.frequency.setValueAtTime(f*m*1.012,t);o.frequency.exponentialRampToValueAtTime(f*m,t+.045);q.gain.value=v;o.connect(q);q.connect(lp);o.start(t);o.stop(t+L+.05)})}
function cDrum(t,v,hi){tone(hi?210:120,t,hi?.12:.26,{to:hi?130:52,sweep:.1,vol:v,dest:SND.mus});noiseHit(t,.05,{type:"lowpass",f:900,vol:v*.35,dest:SND.mus})}
function cCym(t,v){noiseHit(t,.11,{type:"highpass",f:6200,q:.8,vol:v,dest:SND.mus});tone(3170,t,.08,{vol:v*.12,dest:SND.mus})}
function cGong(t,v){[[392,1],[523,.55],[817,.4],[1130,.22]].forEach(([f,k],i)=>tone(f*.94,t,1.7-.25*i,{to:f,sweep:.22,a:.012,vol:v*k,dest:SND.mus}));noiseHit(t,.5,{type:"bandpass",f:1400,q:.8,vol:v*.3,dest:SND.mus})}
function scheduleCny(style){
  const c=SND.ctx,xs=Math.floor((Date.now()+8*HOUR)/(24*HOUR))%CSETS.length,L=CSETS[xs][style],day=style==="day";
  if(!SND.m||SND.m.style!=="c"+style+xs){SND.m={style:"c"+style+xs,si:0,beat:0,rep:0};SND.next=Math.max(SND.next,c.currentTime+.6)}
  const m=SND.m;
  while(SND.next<c.currentTime+.4){
    const [key,bpm]=L[m.si],S0=cSong(key),spb=60/bpm,step=.5,t=SND.next,bt=m.beat;
    if(bt<S0.len){
      S0.ev.forEach(e=>{if(e.t>=bt-1e-6&&e.t<bt+step-1e-6){const tt=t+(e.t-bt)*spb,ac=Math.abs(e.t%S0.bpb)<1e-6;zither(e.p+(day?12:0),tt,ac?.105:.085,day?1.1:1.9);if(m.rep===1&&day)mbox(e.p+12,tt,.03);
        if(e.d>=2)for(let q=1;q<Math.min(e.d*2,6);q++)zither(e.p+(day?12:0),tt+q*spb/2,.026,.5)}});
      const bar=Math.floor(bt/S0.bpb+1e-6),ib=bt-bar*S0.bpb,[root,pcs]=XCH[S0.ch[bar]],lo=48+root-(root>6?12:0),is=x=>Math.abs(ib-x)<1e-6;
      if(is(0)){tone(mtof(lo),t,Math.min(2.2,spb*S0.bpb),{vol:.07,dest:SND.mus});pcs.slice(0,3).forEach(x=>tone(mtof(lo+12+((x-root+12)%12)),t,spb*S0.bpb*.95,{type:"triangle",a:.3,vol:.011,dest:SND.mus}))}
      if(day){const w=S0.bpb===3;if(bar===0&&is(0))cGong(t,.035);
        if(is(0))cDrum(t,.12);if(w?(is(1)||is(2)):is(2))cDrum(t,.06,1);if(!w&&bar%2===1&&(is(3)||is(3.5)))cDrum(t,.06,1);
        if(w?is(1):(is(1)||is(3)))cCym(t,.02);if(bar%4===3&&is(w?2:3))cCym(t+spb*.5,.02)}
      else if(Math.abs(ib%1)<1e-6&&!is(0))zither(lo+12+((pcs[[0,1,2,1][Math.round(ib)%4]%3]-root+12)%12),t,.026,1.2)
    }
    SND.next+=step*spb;m.beat+=step;
    if(m.beat>=S0.len+S0.bpb){m.beat=0;const need=S0.len<40?1:0;if(m.rep<need)m.rep++;else{m.rep=0;m.si=(m.si+1)%L.length}}
  }
}
