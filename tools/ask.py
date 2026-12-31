# 하루 한 질문 q/ 와 q/1/ ~ q/9/ 만들기: 글을 보고 누른 사람이 가장 먼저 보는 가벼운 화면
#   python3 tools/ask.py .
# 대답 하나를 고르면 그 방의 사람이 바로 말해 준다. 질문과 대답은 앱에 있는 말이고 tools/questions.json 에 모아 두었다.
# 사진(bg.jpg)과 글에 뜨는 그림(og.jpg)은 저장소에 있는 것을 그대로 쓴다. 고른 것은 어디에도 남기거나 보내지 않는다.
import base64,html,json,os,subprocess,sys,tempfile
S=sys.argv[1].rstrip('/');T=os.path.dirname(os.path.abspath(__file__))+'/';HOME='https://cjhcjh090-byte.github.io/the-board/'
AREA=['몸','마음','일','관계','즐거움','재정','성찰'];Q=json.load(open(T+'questions.json',encoding='utf8'));e=html.escape
FOOT='<footer><b>일곱 현인의 서재</b>무료이고, 가입도 광고도 없어요.<br>말은 새로 지은 것이고, 그림은 AI로 만들었어요.</footer>'
def font(text):
    with tempfile.TemporaryDirectory() as d:
        open(d+'/t','w',encoding='utf8').write(''.join(sorted(set(text))))
        subprocess.run(['pyftsubset','/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc','--font-number=1','--text-file='+d+'/t','--flavor=woff','--layout-features=kern,palt','--no-hinting','--desubroutinize','--output-file='+d+'/f'],check=True)
        return base64.b64encode(open(d+'/f','rb').read()).decode()
CSS='''*{box-sizing:border-box;margin:0;padding:0}html{background:#000;-webkit-text-size-adjust:100%}
main{position:relative;display:flex;flex-direction:column;justify-content:flex-end;max-width:560px;min-height:100vh;min-height:100svh;margin:auto;overflow:hidden;color:#f5efe2;font-family:s,"Noto Serif KR","Nanum Myeongjo",serif;word-break:keep-all;overflow-wrap:break-word}
img{position:absolute;left:0;top:0;width:100%;height:auto;-webkit-mask:linear-gradient(#000 48%,transparent);mask:linear-gradient(#000 48%,transparent)}
section{position:relative;padding:15vh 24px max(24px,env(safe-area-inset-bottom));animation:in 1s ease both}@keyframes in{from{opacity:0}}
section:before{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(transparent,#000000b8 24%,#000000eb 46%,#000)}
.room,.who{font-size:14px;letter-spacing:.05em;color:#d9ba84}
h1{margin:10px 0 22px;font-size:clamp(23px,6.9vw,31px);font-weight:400;line-height:1.42;letter-spacing:-.03em;text-shadow:0 0 22px #000,0 0 6px #000;transition:font-size .4s}
ol{list-style:none}li+li{margin-top:10px}
button,a{font:inherit;color:inherit;-webkit-tap-highlight-color:transparent}
li button{display:flex;align-items:center;gap:14px;width:100%;min-height:58px;padding:9px 20px 10px;border:1px solid #f3e6c859;border-radius:29px;background:#0d0a07b3;font-size:17px;line-height:1.4;letter-spacing:-.01em;text-align:left;cursor:pointer}li b{font-weight:400;font-size:14px;color:#e0c086}
@media(hover:hover){li button:hover{border-color:#f3e6c8b8;background:#1b150eb3}}li button:active{background:#2a2015}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}.grid li{margin:0}.grid li:last-child:nth-child(odd){grid-column:1/-1}.grid button{justify-content:center}
.done h1{font-size:16px;margin-bottom:6px;color:#d8cfbd}.mine{color:#b9b0a0;font-size:16px;line-height:1.6;margin-bottom:26px}
.say p{margin:12px 0 0;font-size:clamp(18px,5.1vw,21px);line-height:1.68;letter-spacing:-.015em;opacity:0;transform:translateY(5px);transition:opacity .9s ease,transform .9s ease}.say p.on{opacity:1;transform:none}.say p.act{font-size:16px;color:#b9b0a0}
.next{opacity:0;visibility:hidden;transition:opacity .8s ease;margin-top:26px}.next.on{opacity:1;visibility:visible}
.go{display:block;width:max-content;max-width:100%;margin:0 auto;padding:17px 12px;font-size:18px;line-height:1.4;color:#ffe9bd;text-decoration:none;border-bottom:1px solid;border-image:linear-gradient(90deg,transparent,#e2bd78,transparent) 1}
.more{display:flex;justify-content:center;flex-wrap:wrap;gap:0 18px;margin-top:8px}.more button{min-height:50px;padding:0 8px;border:0;background:none;font-size:15px;color:#cbbd9f;cursor:pointer}
footer{margin-top:24px;font-size:13px;line-height:1.75;color:#a99c84;text-align:center}footer b{display:block;font-weight:400;font-size:14px;letter-spacing:.08em;color:#cfb685}
:focus-visible{outline:2px solid #e2bd78;outline-offset:3px}[hidden]{display:none!important}
@media(max-height:620px){section{padding-top:9vh}h1{margin-bottom:14px}li button{min-height:52px}footer{margin-top:14px}.next{margin-top:16px}}
@media(prefers-reduced-motion:reduce){section{animation:none}.say p,.next,h1{transition:none}}'''
JS='''{const A=__A__,U='__U__',$=s=>document.querySelector(s),M=$('main'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;let t=[]
const show=i=>{t.forEach(clearTimeout);t=[];const [mine,...L]=A[i];M.classList.add('done');$('ol').hidden=true;$('.mine').textContent=mine;$('.mine').hidden=false;$('#r').hidden=false
 $('.say').replaceChildren(...L.map(x=>{const p=document.createElement('p');p.textContent=x.replace(/^\\((.+)\\)$/,'$1');if(x[0]==='(')p.className='act';return p}))
 let at=still?0:700;const P=[...document.querySelectorAll('.say p')];P.forEach((p,k)=>{t.push(setTimeout(()=>{p.classList.add('on');p.scrollIntoView({block:'nearest',behavior:still?'auto':'smooth'})},at));at+=still?0:900+L[k].length*34})
 t.push(setTimeout(()=>{$('.next').classList.add('on');$('.next').scrollIntoView({block:'nearest',behavior:still?'auto':'smooth'})},still?0:at-L.at(-1).length*20));$('#r').focus({preventScroll:true})}
document.querySelectorAll('li button').forEach((b,i)=>b.onclick=()=>show(i))
$('.say').onclick=()=>{t.forEach(clearTimeout);document.querySelectorAll('.say p,.next').forEach(p=>p.classList.add('on'))}
$('#again').onclick=()=>{t.forEach(clearTimeout);M.classList.remove('done');$('.next').classList.remove('on');$('#r').hidden=$('.mine').hidden=true;$('ol').hidden=false;$('li button').focus({preventScroll:true})}
$('#ask').onclick=async()=>{const b=$('#ask'),say=x=>{b.textContent=x;setTimeout(()=>b.textContent='친구에게 물어보기',4000)}
 if(navigator.share)try{await navigator.share({title:document.title,url:U});return}catch(x){if(x.name==='AbortError')return}
 try{await navigator.clipboard.writeText(U);say('주소를 복사했어요')}catch{say('주소창의 주소를 보내 주세요')}}}'''
PRE="addEventListener('load',()=>setTimeout(()=>{if(!navigator.connection?.saveData)fetch('%s',{priority:'low'}).catch(()=>{})},1500)) // 읽는 동안 서재의 화면을 미리 받아 둔다"
for x in Q:
    i=x['id'];up='../' if not i else '../../';u=HOME+'q/'+(f'{i}/' if i else '');title=' '.join(x['q']);h1='<br>'.join(e(t) for t in x['q'])
    if i:
        area=AREA[x['room']-1];desc=f"하나 고르면 {x['who']}가 대답해 줘요. 무료이고, 가입도 없어요."
        body=f'''<main><img src=bg.jpg alt="" width=1080 height=1180><section>
<p class=room>‘{area}’의 방에서</p>
<h1>{h1}</h1>
<p class=mine hidden></p>
<ol>{''.join(f'<li><button><b>{k+1}</b>{e(a[0])}</button></li>' for k,a in enumerate(x['a']))}</ol>
<div id=r hidden tabindex=-1 style="outline:none"><p class=who>{e(x['who'])}</p><div class=say aria-live=polite></div>
<div class=next><a class=go href="{up}#{x['room']}">이 방에서 더 이야기하기　→</a><div class=more><button id=again>다른 대답 듣기</button><button id=ask>친구에게 물어보기</button></div></div></div>
{FOOT}</section></main>
<script>{JS.replace('__A__',json.dumps(x['a'],ensure_ascii=False,separators=(',',':'))).replace('__U__',u)}
{PRE%up}</script>'''
    else:
        desc='하나 고르면 그 방에서 기다리던 사람이 말을 걸어요. 무료이고, 가입도 없어요.'
        body=f'''<main><img src=bg.jpg alt="" width=1080 height=1180><section>
<h1>{h1}</h1>
<ol class=grid>{''.join(f'<li><button data-n={k+1}>{e(a[0])}</button></li>' for k,a in enumerate(x['a']))}</ol>
{FOOT}</section></main>
<script>document.querySelectorAll('button').forEach(b=>b.onclick=()=>location.href=b.dataset.n+'/')</script>'''
    F=font(body+'친구에게 물어보기주소를 복사했어요주소창의 주소를 보내 주세요')
    d=f'{S}/q/'+(f'{i}/' if i else '');os.makedirs(d,exist_ok=True)
    open(d+'index.html','w',encoding='utf8').write(f'''<!doctype html>
<html lang=ko><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name=theme-color content="#000000">
<title>{e(title)}</title><meta name=description content="{e(desc)}"><link rel=canonical href="{u}"><link rel=icon type=image/png href={up}icon-192.png>
<meta property=og:type content=website><meta property=og:locale content=ko_KR><meta property=og:site_name content="일곱 현인의 서재"><meta property=og:title content="{e(title)}"><meta property=og:description content="{e(desc)}"><meta property=og:url content="{u}"><meta property=og:image content="{u}og.jpg"><meta property=og:image:width content=1200><meta property=og:image:height content=630><meta name=twitter:card content=summary_large_image>
<style>@font-face{{font-family:s;src:url(data:font/woff;base64,{F})}}
{CSS}</style>
{body}
</html>
''');print(i,os.path.getsize(d+'index.html')//1000,'KB',title)
