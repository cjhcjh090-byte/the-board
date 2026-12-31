/* THE BOARD — 한 번 받은 그림과 글꼴은 이 기기에 담아 두고 다시 받지 않는다 */
const V='__VER__',PAGE='tb-page-'+V,MEDIA='tb-media',FILES=new Set(__FILES__),ROOT=new URL('./',location.href).pathname
const name=u=>new URL(u,location.href).pathname.split('/media/')[1]
self.addEventListener('install',e=>e.waitUntil(caches.open(PAGE).then(c=>c.addAll(['./','manifest.webmanifest','icon-192.png'].map(u=>new Request(u,{cache:'no-cache'})))).then(()=>self.skipWaiting())))
self.addEventListener('activate',e=>e.waitUntil((async()=>{
 for(const k of await caches.keys())if(k!==PAGE&&k!==MEDIA)await caches.delete(k) // 9.32까지 쓰던 것도 함께 비운다
 const c=await caches.open(MEDIA);for(const r of await c.keys())if(!FILES.has(name(r.url)))await c.delete(r)
 await self.clients.claim()})()))
const put=async(key,res)=>{try{await (await caches.open(MEDIA)).put(key,res)}catch{}}
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url)
 if(r.method!=='GET'||u.origin!==location.origin||r.headers.has('range'))return // 음악과 목소리는 브라우저가 직접 이어 받는다
 if(u.pathname.includes('/media/')){const key=u.origin+u.pathname
  e.respondWith((async()=>{const hit=await caches.match(key,{cacheName:MEDIA,ignoreVary:true});if(hit)return hit
   const res=await fetch(r);if(res.status===200&&FILES.has(name(key)))e.waitUntil(put(key,res.clone()));return res})());return}
 // 화면은 늘 새 것인지 물어보고 연다(그대로면 다시 받지 않는다). 4초 안에 답이 없거나 끊겼으면 담아 둔 것으로 연다. 건넨 주소(s/1/ 같은 곳)는 다른 화면이라 건드리지 않는다
 if(r.mode==='navigate'&&(u.pathname===ROOT||u.pathname===ROOT+'index.html'))e.respondWith((async()=>{const old=()=>caches.match('./',{cacheName:PAGE})
  const net=fetch(r.url,{cache:'no-cache'}).then(res=>{if(res.ok){const c=res.clone();e.waitUntil(caches.open(PAGE).then(k=>k.put('./',c)).catch(()=>{}))}return res})
  const slow=new Promise(ok=>setTimeout(async()=>{const m=await old();if(m)ok(m)},4000))
  try{return await Promise.race([net,slow])}catch{return await old()||Response.error()}})())})
self.addEventListener('message',e=>{const L=e.data?.keep;if(!Array.isArray(L))return
 e.waitUntil((async()=>{const c=await caches.open(MEDIA);for(const u of L)if(FILES.has(name(u))&&!await c.match(u))try{const r=await fetch(u);if(r.status===200)await c.put(u,r)}catch{}})())})
