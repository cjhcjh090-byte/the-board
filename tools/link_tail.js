
/* 링크판: 언제 무엇을 미리 받을지 */
{const SHORE=__SHORE__.map(net127.url),ROUND=__ROUND__.map(net127.url),launch0=launch,ready0=readyU,peek0=Sound18.peek,N=net127,HALL=[atriumURI,...portraits.map(n=>media[n]),...SHORE,media[17]]
 launch=function(i,mode='resume'){launch0(i,mode);if(frame&&active===i)N.wait(mode)}
 readyU=function(){ready0();N.done();setTimeout(()=>N.warm(HALL),modeU==='intro'?600:15000)} // 건네받은 주소로 방에 바로 들어온 사람은 서재를 본 적이 없다. 방이 다 열린 뒤에 받아 둔다
 let t=0;Sound18.peek=function(i,moved){peek0(i,moved);clearTimeout(t);t=setTimeout(()=>{if(!frame&&document.querySelector('#rotunda'))N.warm([...SHORE,media[17],...N.of(i)])},moved?1600:900)} // 별 하나에 머무르면 그 방을
 window.near127=i=>N.warm(i<6?N.of(i+1):ROUND) // 방의 끝이 가까워지면 다음 방을
 const mirror0=mirror;mirror=function(){const v=mirror0();N.warm(ROUND);return v}
 // 다시 올 때 바로 열리도록 이 기기에 담아 둔다. 한 번 들어가 본 방은 인터넷이 끊겨도 열린다
 if('serviceWorker' in navigator&&/^https:|^http:\/\/localhost/.test(location.href))addEventListener('load',()=>{
  navigator.serviceWorker.register('sw.js').then(r=>r.update()).catch(()=>{})
  const keep=()=>{try{const L=[window,frame?.contentWindow].flatMap(w=>w?w.performance.getEntriesByType('resource'):[]).map(e=>e.name.split('?')[0]).filter(u=>u.includes('/media/')&&!/\.(mp3|m4a)$/.test(u));navigator.serviceWorker.controller?.postMessage({keep:[...new Set(L)]})}catch{}}
  setTimeout(keep,9000);addEventListener('visibilitychange',()=>{if(document.hidden)keep()})})}
