import sys
for P in sys.argv[1:]:
    s=open(P).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(P,s.count(a),a[:80]);s=s.replace(a,b)
    rep('const p=d.float||d.fixed?d.p:at(id);if(!p)continue;','const p=d.float?((S.floatPos||{})[id]||d.p):d.fixed?d.p:at(id);if(!p)continue;')
    rep('if(o.userData.decoId&&FLOORD[o.userData.decoId])return{id:o.userData.decoId};o=o.parent}}\n   return null; }'.replace('\n   ','\n  ') if False else 'if(o.userData.decoId&&FLOORD[o.userData.decoId])return{id:o.userData.decoId};','if(o.userData.decoId&&(FLOORD[o.userData.decoId]||isFloatDeco(o.userData.decoId)))return{id:o.userData.decoId};')
    rep('function slotOwner(si){','function isFloatDeco(id){const d=typeof NEWM!=="undefined"&&NEWM[id];return!!(d&&d.float&&!d.room&&S&&S.deco[id]&&(XMAS||!id.startsWith("xm_")))}\nfunction floatPlaced(){return S&&typeof NEWM!=="undefined"?Object.keys(NEWM).filter(isFloatDeco):[]}\nfunction floatAt(id){const d=NEWM[id];return(S.floatPos||{})[id]||d.p}\nfunction slotOwner(si){')
    rep('const own=slotOwner(si),fitsSel=!arrSel||sl[3]>=FLOORD[arrSel][1];','const own=slotOwner(si),fitsSel=!arrSel||isFloatDeco(arrSel)||sl[3]>=FLOORD[arrSel][1];')
    rep('''ring.rotation.x=-Math.PI/2;ring.position.set(sl[0],.24,sl[1]);ring.userData.si=si;ring.renderOrder=4;markG.add(ring);
  });
}''','''ring.rotation.x=-Math.PI/2;ring.position.set(sl[0],.24,sl[1]);ring.userData.si=si;ring.renderOrder=4;markG.add(ring);
  });
  if(arrSel&&isFloatDeco(arrSel)){const p=floatAt(arrSel),r=new THREE.Mesh(ringGeo,new THREE.MeshBasicMaterial({color:0xffb000,transparent:true,opacity:.95,depthWrite:false}));r.rotation.x=-Math.PI/2;r.position.set(p[0],.25,p[1]);r.scale.setScalar(1.25);r.renderOrder=5;markG.add(r)}
}''')
    rep('''function arrangeTap(e){
  const h=arrPick(e);''','''function arrangeTap(e){
  const h=arrPick(e);
  if(h&&h.id&&isFloatDeco(h.id)&&arrSel!==h.id&&!(arrSel&&isFloatDeco(arrSel)&&false)){arrSel=h.id;sfx("click");arrRefresh();arrMsg("再點一個圓圈，"+((SHOP.find(x=>x.id===h.id)||{}).name||"它")+"就會飄過去。");return}
  if(arrSel&&isFloatDeco(arrSel)&&h){
    if(h.id===arrSel){arrSel=null;arrRefresh();return}
    let si=h.si;if(si==null&&h.id)si=decoLayout()[h.id];
    if(si!=null&&SLOTS[si]){S.floatPos=S.floatPos||{};S.floatPos[arrSel]=[SLOTS[si][0],SLOTS[si][1]];arrSel=null;sfx("pop");save();arrRefresh();arrMsg("搬好了！還可以再點別的裝飾。")}
    return}''')
    rep('function arrRefresh(){buildDeco();buildMarks();$("arrRot").disabled=!arrSel;','function arrRefresh(){buildDeco();buildMarks();$("arrRot").disabled=!arrSel;if(arrSel&&isFloatDeco(arrSel)){arrMsg("再點一個圓圈，它就會飄過去。");return}')
    rep('arrMsg(floorPlaced().length?"點一個想移動的裝飾。"','arrMsg(floorPlaced().length||floatPlaced().length?"點一個想移動的裝飾。"')
    rep('(floorPlaced().length?"enterArrange()":"arrNeed()")','(floorPlaced().length||floatPlaced().length?"enterArrange()":"arrNeed()")')
    open(P,'w').write(s);print(P,'ok')
