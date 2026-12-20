# 9.31 기록을 믿을 수 있게 — 원래 정의를 그 자리에서 고친다 (파일 끝 덮어쓰기 없음)
def apply(s):
    R=[]
    # A1 심층 짝 찾기 함수: buildPrompt66 바로 앞에
    R.append(("function buildPrompt66(){",r"""/* 9.31 지혜의 샘 심층: 실제로 지나온 심층 대본의 질문과 그때 고른 답을 짝지어 싣는다. 짝을 확정할 수 없으면 싣지 않는다. */
function deepPairs66(i){
 const out=[];let L
 try{L=[doc64,marcus64,drucker64,adler64,davinci64,buffett64,socrates64][i][1]}catch{return out}
 if(!Array.isArray(L))return out
 const on=e=>{try{return !e.test||!!e.test()}catch{return false}}
 const flat=t=>String(t||'').replace(/\s+/g,' ').trim()
 const scored=j=>/^[1-5]$/.test(String(j))
 const byKey={}
 L.forEach((e,k)=>{if(e&&e.options&&e.j!=null&&!scored(e.j))(byKey[e.j]=byKey[e.j]||[]).push(k)})
 const seen=new Set()
 L.forEach(e=>{
  if(!e||!e.options||e.j==null||scored(e.j))return
  const key=String(e.j);if(seen.has(key))return;seen.add(key)
  const val=S.a[i+'-'+key]
  if(!Number.isInteger(val)||val<0)return
  const cand=byKey[e.j].filter(x=>on(L[x])&&val<L[x].options.length&&(!L[x].visible||L[x].visible(val)))
  if(!cand.length||new Set(cand.map(x=>L[x].options[val])).size!==1)return
  const at=cand[0];let q=''
  for(let t=at-1;t>=0;t--){const x=L[t];if(x.options&&on(x))break;if(x.text&&x.who&&x.who!=='나'&&x.who!=='장면'&&!x.silence&&on(x)){q=flat(x.text);break}}
  if(!q||!/[?？]/.test(q))return  /* 물음이 아닌 장면 대사(비채점 연결 대사)는 싣지 않는다 */
  if(q.length>160)q=q.slice(0,158)+'…'
  out.push({key,q,a:flat(L[at].options[val]),n:/n$/.test(key),at})
 })
 return out.sort((x,y)=>x.at-y.at)
}
function buildPrompt66(){"""))
    # A2 고정 순회 6~9 → 실제 경로
    R.append(("""  if(o.deep){
   for(let j=6;j<=9;j++){
    let y=answer(i,j)
    if(y){
     lines.push('  · [심층] '+D[i][j][0]+' → '+y)
     let z=D[i][j][1][get(i,j)]?.[2]?.[S.a[i+'-'+j+'n']]
     if(z)lines.push('    ↳ '+z[0])
    }
   }
  }""","""  if(o.deep)deepPairs66(i).forEach(d=>lines.push(d.n?'    ↳ '+d.q+' → '+d.a:'  · [심층] '+d.q+' → '+d.a))"""))
    # A3 심층 대화를 새로 시작할 때 지난 회차 답이 섞이지 않게
    R.append(("if(deep){for(let j=6;j<10;j++){delete S.a[i+'-'+j];delete S.a[i+'-'+j+'n']}}",
              "if(deep){for(let j=6;j<10;j++){delete S.a[i+'-'+j];delete S.a[i+'-'+j+'n']}try{[doc64,marcus64,drucker64,adler64,davinci64,buffett64,socrates64][i][1].forEach(e=>{if(e&&e.options&&e.j!=null&&!/^[1-5]$/.test(String(e.j)))delete S.a[i+'-'+e.j]})}catch{}}"))
    # B1 순위 해석 하나로
    R.append(("function mirrorPattern65(a){","""/* 9.31 순위 해석 하나로: 0개 보류 · 1개는 그 영역만 · 전부 같으면 우열 없음 · 일부 같으면 공동 */
function rank65(v,order){const n=order.length;if(!n)return {n,all:false,hi:[],lo:[]}
 const r=i=>Math.round(v[i]),vals=order.map(r),mx=Math.max(...vals),mn=Math.min(...vals)
 return {n,all:n>1&&mx===mn,hi:order.filter(i=>r(i)===mx),lo:order.filter(i=>r(i)===mn)}}
function names65(s){return s.map(i=>areas[i]).join('·')}
function mirrorPattern65(a){"""))
    R.append(("let lo=order[0],hi=order[order.length-1],spread=v[hi]-v[lo]\n",
              "let lo=order[0],hi=order[order.length-1],spread=v[hi]-v[lo]\n const R65=rank65(v,order),LN=names65(R65.lo),HN=names65(R65.hi)\n"))
    R.append((" }else if(lowCount>=2||(total!=null&&total<45)){",
              """ }else if(R65.all){
  tag=R65.n===7?'고르게 빛나는 일곱 별':'같은 밝기로 켜진 '+R65.n+'개의 별'
  lead=v[lo]<42?'켜진 별들이 모두 같은 밝기로 흐려져 있어요. 어느 한 곳을 탓하지 않아도 됩니다. 오늘은 마음 가는 곳에 작은 숨 한 번이면 충분합니다.':'켜진 별들이 모두 같은 밝기('+fmt(v[lo])+'점)로 빛나고 있습니다. 어느 쪽이 더 낫다고 가르지 않겠습니다.'
 }else if(lowCount>=2||(total!=null&&total<45)){"""))
    R.append(("return {tag,lead,lo,hi,spread,v,count,total,order}","return {tag,lead,lo,hi,spread,v,count,total,order,rank:R65}"))
    # B2 거울 본문의 '가장 빛나는/먼저 살필 별'
    R.append(("  if(hiEx&&v[h]>=55)quoteParts+='<div class=\"m65-quote\"><strong>가장 빛나는 별 · '+areas[h]+' ('",
              "  const RK=rank65(v,order)\n  if(RK.n>1&&!RK.all&&hiEx&&v[h]>=55)quoteParts+='<div class=\"m65-quote\"><strong>가장 빛나는 별 · '+names65(RK.hi)+' ('"))
    R.append(("  if(loEx&&loEx.low.score<2)quoteParts+='<div class=\"m65-quote\"><strong>먼저 살필 별 · '+areas[i]+' ('",
              "  if(RK.n>1&&!RK.all&&loEx&&loEx.low.score<2)quoteParts+='<div class=\"m65-quote\"><strong>먼저 살필 별 · '+names65(RK.lo)+' ('"))
    # B3 별자리 문구·표시
    R.append(("   const lo=order[0],hi=order.at(-1)\n   const star=(k)=>{",
              "   const lo=order[0],hi=order.at(-1)\n   const RK=rank65(v,order),LO=RK.n>1&&!RK.all?RK.lo:[]\n   const star=(k)=>{"))
    R.append(("'<g class=\"s112'+(k===lo?' lo112':'')","'<g class=\"s112'+(LO.includes(k)?' lo112':'')"))
    R.append(("(k===lo?'<circle class=\"ring112\"","(LO.includes(k)?'<circle class=\"ring112\""))
    R.append(("(k===lo?'<text class=\"here112\"","(k===LO[0]?'<text class=\"here112\""))
    R.append(("'<p class=\"cap112\">가장 밝게 빛나는 별은 <b style=\"color:'+colors[hi]+'\">'+areas[hi]+'</b>,<br>지금 가장 빛이 필요한 별은 <b style=\"color:'+colors[lo]+'\">'+areas[lo]+'</b>입니다.</p>'",
              "'<p class=\"cap112\">'+(RK.n===1?'지금은 <b style=\"color:'+colors[lo]+'\">'+areas[lo]+'</b>의 별만 켜져 있습니다.':RK.all?(RK.n===7?'일곱 별이 모두 같은 밝기로 빛나고 있습니다.':'켜진 '+RK.n+'개의 별이 모두 같은 밝기로 빛나고 있습니다.'):'가장 밝게 빛나는 별은 '+RK.hi.map(k=>'<b style=\"color:'+colors[k]+'\">'+areas[k]+'</b>').join('·')+',<br>지금 가장 빛이 필요한 별은 '+RK.lo.map(k=>'<b style=\"color:'+colors[k]+'\">'+areas[k]+'</b>').join('·')+'입니다.')+'</p>'"))
    R.append(("     '<div class=\"step112\" style=\"--c:'+colors[lo]+'\"><small>여기서부터 · 작은 한 걸음</small><p>'+esc(stepFor(lo,a))+'</p><span>— '+esc(names[lo])+'</span></div>'+",
              "     (RK.all?'':'<div class=\"step112\" style=\"--c:'+colors[lo]+'\"><small>'+(RK.n===1?'작은 한 걸음':'여기서부터 · 작은 한 걸음')+'</small><p>'+esc(stepFor(lo,a))+'</p><span>— '+esc(names[lo])+'</span></div>')+"))
    # C 처음부터 다시하기: 기록은 지키고, 지금 여정만 보관한 뒤 새로
    R.append(("""window.resetFromStart962=function(){
 try{
  if(!confirm('지금까지의 진행 기록을 비우고 맨 처음(입장 의식·1장)부터 다시 시작할까요?'))return
  try{
   Object.keys(localStorage).forEach(k=>{if(/^board/i.test(k))localStorage.removeItem(k)})
  }catch{}
  try{if(typeof modal!=='undefined'&&modal.open)modal.close()}catch{}
  location.reload()
 }catch(err){
  try{if(typeof restart==='function')restart()}catch{}
 }
}""","""/* 9.31 처음부터 다시하기: 대화록·노트·평가 기록·설정은 그대로, 지금 여정은 보관한 뒤 입장 의식부터 새로 */
function archiveJourney962(){
 const has=Object.keys(S.a||{}).some(k=>valid(S.a[k]))
 S.history=Array.isArray(S.history)?S.history:[]
 if(S.done){
  const same=h=>h&&JSON.stringify(h.a)===JSON.stringify(S.a)
  const mine=S.jid962!=null?S.history.find(h=>h&&h.jid===S.jid962):null
  if(mine){if(!same(mine))mine.a={...S.a}}
  else if(has&&!S.history.some(same))S.history.unshift({date:date(),a:{...S.a}})
 }else if(has){S.archived962=Array.isArray(S.archived962)?S.archived962:[];S.archived962.unshift({date:date(),a:{...S.a},i:S.i,druckerCorrection:S.druckerCorrection,adlerCorrection:S.adlerCorrection})}
 Object.assign(S,empty(),{kept:null,revisit:false,folio64:null});delete S.druckerCorrection;delete S.adlerCorrection;delete S.jid962
}
/* 여정 완료: 평가 스냅샷을 정확히 한 번 */
function completeJourney962(){
 if(S.done)return false
 S.done=true;S.jid962=S.jid962||Date.now()
 S.history=Array.isArray(S.history)?S.history:[]
 if(!S.history.some(h=>h&&h.jid===S.jid962))S.history.unshift({date:date(),a:{...S.a},jid:S.jid962})
 return true
}
window.resetFromStart962=function(){
 if(!confirm('지금 여정은 기록에 보관하고, 맨 처음(입장 의식·1장)부터 다시 시작할까요?\\n대화록·지혜 노트·평가 기록·설정은 그대로 남습니다.'))return
 archiveJourney962();save()
 try{if(typeof modal!=='undefined'&&modal.open)modal.close()}catch{}
 location.reload()
}
/* 모든 기록 지우기: 이 앱이 쓰는 키만, 삭제 범위와 백업을 먼저 안내 */
const APPKEYS962=['board6.4.4','board6.4.3','board6.4.2','board6.4.1','board6.3','board6.0','board7.3.taps','tb_lite126']
window.wipeAll962=function(){
 sheet('모든 기록 지우기','<p>이 기기에 저장된 THE BOARD의 기록을 모두 지웁니다. 되돌릴 수 없어요.</p><p><b>지워지는 것</b> — 지금 여정과 답, 보관한 여정, 시간의 서가(대화록), 지혜 노트, 삶의 거울 평가 기록, 간직한 카드, 글자·화면 설정, 예전 버전에서 남은 기록</p><p><b>남는 것</b> — 같은 주소의 다른 앱이나 다른 사이트의 기록</p><p>지우기 전에 백업 파일을 받아 두기를 권해요.</p>'+act('먼저 백업 받기','backup()')+btn('백업 없이 모두 지우기','wipeAllNow962()')+btn('그만두기','modal.close()'))
}
window.wipeAllNow962=function(){
 if(!confirm('정말 모든 기록을 지울까요? 되돌릴 수 없습니다.'))return
 window.__wiped962=true
 APPKEYS962.forEach(k=>{try{localStorage.removeItem(k)}catch{}})
 try{modal.close()}catch{}
 location.reload()
}"""))
    R.append(("function restart(){if(confirm('이전 서책과 평가, 노트는 보존됩니다. 새 여정을 시작할까요?')){Object.assign(S,empty(),{kept:null,revisit:false});save();resume()}}",
              "function restart(){resetFromStart962()}"))
    R.append(("function save(){try{localStorage.setItem(key,JSON.stringify(S))}","function save(){if(window.__wiped962)return;try{localStorage.setItem(key,JSON.stringify(S))}"))
    # 보관한 여정을 기록 화면에서 볼 수 있게
    R.append(("+act('기록 백업','backup()')+btn('백업 복원', \"restore()\"))}",
              "+((S.archived962||[]).length?'<h3>보관한 여정</h3>'+S.archived962.map((x,i)=>btn(esc(x.date)+'　·　'+scores(x.a).count+' / 35 응답','pastArch962('+i+')')).join(''):'')+act('기록 백업','backup()')+btn('백업 복원', \"restore()\"))}\nfunction pastArch962(i){const x=(S.archived962||[])[i];if(!x)return;shown=x.a;sheet(esc(x.date)+' · 보관한 여정',chart(shown)+'<p>'+insight(shown)+'</p>')}"))
    R.append(("r('처음부터 다시하기','resetFromStart962()','입장 의식·1장부터 새로 시작')+(S.done?r('새로운 여정','restart()'):'')",
              "r('처음부터 다시하기','resetFromStart962()','기록은 두고 입장 의식부터')+r('모든 기록 지우기','wipeAll962()','백업 안내 후 삭제')"))
    # 원탁회의: 한 영역의 유효 응답이 하나도 없을 때 멈추던 문제 (검증 중 발견)
    R.append(("let j=labels[i].map((_,k)=>k+1).filter(k=>valid(get(i,k))).sort((a,b)=>get(i,a)-get(i,b))[0],a=answer(i,j)",
              "let j=labels[i].map((_,k)=>k+1).filter(k=>valid(get(i,k))).sort((a,b)=>get(i,a)-get(i,b))[0],a=j?answer(i,j):''"))
    # (a) 완료 시 평가 이력: 소크라테스 정상 완료 경로와 finish 경로 모두 정확히 한 번
    R.append(("function finishSoc647(dest){\n S.folio64=null;stop64();S.done=true;save()","function finishSoc647(dest){\n S.folio64=null;stop64();if(!S.revisit)completeJourney962();save()"))
    R.append(("if(S.i===6){S.done=true;S.history.unshift({date:date(),a:{...S.a}});return mirror()}","if(S.i===6){completeJourney962();save();return mirror()}"))
    R.append(("  if(f.deep||S.revisit){S.folio64=null;return finish()}\n  S.folio64=null;S.done=true;return mirror()","  if(f.deep||S.revisit){S.folio64=null;return finish()}\n  S.folio64=null;completeJourney962();save();return mirror()"))
    # (b) 거울 요약 문장에도 공동 이름
    R.append(("__MP65__",None))
    # (c) 교차 해석: 동점이면 모든 조합에서 성립하는 규칙만, 전부 동점·한 영역이면 생략
    R.append(("""function crossInsight65(p,a){
 if(!p.order||p.order.length<2)return ''
 let {lo,hi,v}=p
 if(lo===0&&(hi===2||hi===5))return""","""function crossInsight65(p,a){
 if(!p.order||p.order.length<2)return ''
 let {v}=p,RK=p.rank||rank65(v,p.order)
 if(RK.all||RK.n<2)return ''
 const every=f=>RK.lo.every(l=>RK.hi.every(h=>f(l,h)))
 const LN=names65(RK.lo),HN=names65(RK.hi),lv=v[RK.lo[0]],hv=v[RK.hi[0]]
 if(every((lo,hi)=>lo===0&&(hi===2||hi===5)))return"""))
    R.append(("""'
 if(lo===1&&lo!==hi&&(v[3]!=null&&v[3]<55))return""","""'
 if(every((lo,hi)=>lo===1&&lo!==hi&&(v[3]!=null&&v[3]<55)))return"""))
    R.append(("""'
 if((lo===4||lo===6)&&(hi===2||hi===5))return""","""'
 if(every((lo,hi)=>(lo===4||lo===6)&&(hi===2||hi===5)))return"""))
    R.append(("""'
 if(lo===5&&(hi===3||hi===4))return""","""'
 if(every((lo,hi)=>lo===5&&(hi===3||hi===4)))return"""))
    R.append(("""'
 if(lo===3&&hi===2)return""","""'
 if(every((lo,hi)=>lo===3&&hi===2))return"""))
    R.append(("""'
 if(lo===2&&hi===6)return""","""'
 if(every((lo,hi)=>lo===2&&hi===6))return"""))
    R.append((""" if(v[hi]-v[lo]<=14&&v[lo]>=65)return areas[hi]+'에서 시작된 안정감이 다른 영역까지 고르게 번지고 있습니다. 지금 이 리듬을 지켜 준 가장 작은 습관 하나를 잊지 않도록 적어 두세요.'
 return areas[hi]+'('+fmt(v[hi])+'점)에서 이미 스스로를 지탱하는 힘을 보여주고 있습니다. 그 힘을 '+areas[lo]+'('+fmt(v[lo])+'점) 쪽으로 조금만 옮겨 오면 전체 균형이 한결 부드러워집니다.'""",
              """ if(hv-lv<=14&&lv>=65)return HN+'에서 시작된 안정감이 다른 영역까지 고르게 번지고 있습니다. 지금 이 리듬을 지켜 준 가장 작은 습관 하나를 잊지 않도록 적어 두세요.'
 return HN+'('+fmt(hv)+'점)에서 이미 스스로를 지탱하는 힘을 보여주고 있습니다. 그 힘을 '+LN+'('+fmt(lv)+'점) 쪽으로 조금만 옮겨 오면 전체 균형이 한결 부드러워집니다.'"""))
    # (d) 상세 해석: 전부 동점이면 영역 인용 생략, 공동이면 공동 영역을 함께 인용
    R.append(("""function insight(a){
 let p=mirrorPattern65(a)
 if(!p.order||!p.order.length)return '한 영역에 세 가지 이상 답하면 그곳의 별이 밝아집니다.'
 let loEx=areaExtremes65(p.lo,a),hiEx=areaExtremes65(p.hi,a)
 let parts=[p.lead]
 if(loEx&&loEx.low.score<2){
  parts.push(areas[p.lo]+'의 ‘'+loEx.low.label+'’에 대해 “'+loEx.low.ans+'”라고 답하셨습니다.')
 }else if(hiEx){
  parts.push(areas[p.hi]+'의 ‘'+hiEx.high.label+'’에서 가장 분명한 힘이 보입니다.')
 }""","""function insight(a){
 let p=mirrorPattern65(a)
 if(!p.order||!p.order.length)return '한 영역에 세 가지 이상 답하면 그곳의 별이 밝아집니다.'
 const RK=p.rank||rank65(p.v,p.order)
 let parts=[p.lead]
 if(!RK.all){
  const lows=RK.lo.map(i=>[i,areaExtremes65(i,a)]).filter(([i,x])=>x&&x.low.score<2)
  if(lows.length)parts.push(lows.slice(0,2).map(([i,x])=>areas[i]+'의 ‘'+x.low.label+'’에 대해 “'+x.low.ans+'”').join(', ')+'라고 답하셨습니다.')
  else if(RK.n>1){const hs=RK.hi.map(i=>[i,areaExtremes65(i,a)]).filter(([i,x])=>x);if(hs.length)parts.push(hs.slice(0,2).map(([i,x])=>areas[i]+'의 ‘'+x.high.label+'’').join(', ')+'에서 가장 분명한 힘이 보입니다.')}
 }"""))
    # (e) 돌봄 우선 3개 영역: 경계 동점은 함께, 전부 동점이면 7개 모두
    R.append((" let focusIdx=(o.focus==='top3'&&order.length>3)?order.slice(0,3):areas.map((_,i)=>i)",
              " const RKf=rank65(v,order);let focusIdx=areas.map((_,i)=>i),focusNote=''\n if(o.focus==='top3'&&order.length>3){if(RKf.all)focusNote=' (모든 영역이 같은 밝기라 7개 영역 모두)';else{const cut=Math.round(v[order[2]]);focusIdx=order.filter((i,k)=>k<3||Math.round(v[i])===cut);focusNote=' (돌봄 우선 '+focusIdx.length+'개 영역 집중'+(focusIdx.length>3?', 동점 포함':'')+')'}}"))
    R.append((" lines.push('# 영역별 응답'+(o.focus==='top3'&&order.length>3?' (돌봄 우선 3개 영역 집중)':''))"," lines.push('# 영역별 응답'+focusNote)"))
    # (f) 심층 대화 제외 옵션: 심층에서 나온 문장(1-8 고요함의 체감)도 따른다
    R.append((" if(get(1,8)===1&&get(1,'8n')>=0&&!D[1][8]?.[1]?.[1]?.[2]){"," if(o.deep&&get(1,8)===1&&get(1,'8n')>=0&&!D[1][8]?.[1]?.[1]?.[2]){"))
    for a,b in R:
        if a=='__MP65__':
            i=s.find('function mirrorPattern65(a){');j=s.find('\n}\n',i);body=s[i:j]
            k=body.find('const R65=rank65(v,order),LN=names65(R65.lo),HN=names65(R65.hi)\n');assert k>0
            head,tail=body[:k],body[k:]
            tail=tail.replace("areas[lo]","LN").replace("areas[hi]","HN")
            s=s[:i]+head+tail+s[j:];continue
        n=s.count(a);assert n==1,(n,a[:80]);s=s.replace(a,b)
    return s
