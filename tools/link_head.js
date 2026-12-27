/* ===== 링크판 =====
   사진·음악·목소리를 한 파일에 담지 않고 옆에 나눠 두었다. 지금 볼 것부터 받고, 다음에 볼 것은 조용히 미리 받아 둔다.
   대사·점수·기록·장면은 파일 하나로 된 판과 똑같다. */
const net127=window.net127=(()=>{
 const url=u=>new URL(u,document.baseURI).href
 // 반쯤 받은 사진을 그림판에 올리면 검은 채로 굳는다. 다 받은 사진만 있는 것으로 친다. 받다가 끊기면 다시 받는다
 function img(w){
  const P=w.HTMLImageElement.prototype,d=Object.getOwnPropertyDescriptor(P,'naturalWidth')
  Object.defineProperty(P,'naturalWidth',{configurable:true,enumerable:true,get(){return this.complete?d.get.call(this):0}})
  w.addEventListener('error',e=>{const m=e.target;if(m.tagName!=='IMG'||!m.src.includes('/media/'))return
   const n=m.n127=(m.n127||0)+1;if(n>6)return;const u=m.src.split('?')[0]+'?'+n
   if(n<3)m.src=u;else setTimeout(()=>{if(m.isConnected)m.src=u},n*700)},true)
  w.document.addEventListener('load',e=>{const m=e.target;if(m.tagName==='IMG')m.classList.add('in127')},true)} // load는 창까지 올라오지 않는다
 img(window)
 // 미리 받기: 한 번에 두 개씩, 방을 여는 동안에는 쉰다. 데이터 절약을 켰거나 느린 통신이면 하지 않는다
 const c=navigator.connection,thrifty=()=>!!c&&(c.saveData||/2g|3g/.test(c.effectiveType||'')),had=new Set();let line=[],busy=0,hold=false
 function pump(){while(!hold&&busy<2&&line.length){const u=line.shift();busy++;fetch(u,{priority:'low'}).then(r=>{if(!r.ok)throw 0;return r.blob()}).catch(()=>had.delete(u)).finally(()=>{busy--;pump()})}}
 function warm(list){if(thrifty())return;for(const u of list)if(typeof u==='string'&&!had.has(u)){had.add(u);line.push(u)}pump()}
 const of=i=>[...docs[i].matchAll(/<img[^>]*src="@@(\d+)@@"/g)].map(m=>media[m[1]])
 // 방 문서: 여는 장면은 문과 못, 소리 셋만 쓰므로 나머지를 기다리지 않는다
 function room(s,mode){
  s=s.replace('<style',()=>'\x3cscript>parent.net127.img(window)\x3c/script><style')
  return mode==='intro'||mode==='replay'?s.replace(/<img hidden id="im[^"]*" src="@@\d+@@">/g,m=>m.replace('src=','data-src='))
   .replace(/<audio[^>]*>/g,m=>/id="?(bowl|wood|fxwalk)\b/.test(m)?m:m.replace(' preload=auto','').replace('<audio','<audio preload=none')):s}
 // 기다리는 동안: 조금 길어질 때만 가는 금색 선이 받은 만큼 차오른다
 let t=0
 function wait(mode){clearInterval(t);hold=true;const w=document.querySelector('#wait'),t0=performance.now();w.classList.remove('slow','late');w.style.setProperty('--p','0%')
  t=setInterval(()=>{if(!frame||w.hidden)return done(0)
   try{const a=[...frame.contentDocument.images].filter(m=>m.src);if(a.length)w.style.setProperty('--p',Math.round(100*a.filter(m=>m.complete).length/a.length)+'%')}catch{}
   const s=performance.now()-t0;if(s>900)w.classList.add('slow');if(s>15000)w.classList.add('late')},120)}
 function done(){clearInterval(t);document.querySelector('#wait').classList.remove('slow','late');hold=false;pump()}
 return {url,img,warm,of,room,wait,done,thrifty,get state(){return {had:had.size,line:line.length,busy,hold}}}
})()
