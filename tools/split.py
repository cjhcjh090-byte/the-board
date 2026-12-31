# 링크판 만들기: 파일 하나로 된 THE_BOARD.html → index.html + media/ + sw.js + manifest.webmanifest
#   python3 tools/split.py THE_BOARD.html .
# 사진·음악·목소리는 바이트 하나 바꾸지 않고 꺼내기만 한다. 아이콘과 og.jpg, 건넨 문장 주소(s/)는 저장소에 있는 것을 그대로 쓴다.
import re,json,base64,hashlib,os,shutil,gzip,sys
SRC,S=sys.argv[1:3];T=os.path.dirname(os.path.abspath(__file__))+'/'
HOME='https://cjhcjh090-byte.github.io/the-board/'
t=open(SRC,encoding='utf8').read()
shutil.rmtree(S+'/media',ignore_errors=True);os.makedirs(S+'/media')
EXT={'font/otf':'otf','image/webp':'webp','image/jpeg':'jpg','image/png':'png','audio/mpeg':'mp3','audio/mp4':'m4a'}
files={}
def put(uri,name):
    m=re.match(r'data:([^;,]+)(?:;[^,]*)?;base64,(.+)$',uri,re.S);b=base64.b64decode(m[2],validate=True)
    f=f"media/{name}.{hashlib.sha256(b).hexdigest()[:8]}.{EXT[m[1]]}"
    open(f'{S}/{f}','wb').write(b);files[f]=len(b);return f
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]);t=t.replace(a,b)

# 1. 방에서 쓰는 144개
k=t.index('],media=["')+len('],media=');media,e=json.JSONDecoder().raw_decode(t[k:k+75_000_000])
assert len(media)==144
docs,_=json.JSONDecoder().raw_decode(t[t.index('const docs=')+len('const docs='):][:9_000_000])
SAGE=['hippocrates','marcus','drucker','adler','davinci','buffett','socrates'];name={}
for r,d in enumerate(docs):
    for m in re.finditer(r'<(?:img|audio)[^>]*?id="?([\w-]+)[^>]*?@@(\d+)@@',d):name.setdefault(int(m[2]),(SAGE[r],re.sub('^im','',m[1])))
use={n:sum(f'@@{n}@@' in d for d in docs) for n in range(len(media))}
name={n:(a+'-'+b if use[n]<3 else b) for n,(a,b) in name.items()};name[0]='story'
paths=[put(u,f'{i:03d}-{name.get(i,"x")}') for i,u in enumerate(media)]
t=t[:k]+json.dumps(paths,ensure_ascii=False)+'.map(net127.url)'+t[k+e:]

# 2. 바깥 화면에 박혀 있던 것
def lift(pat,nm,wrap="net127.url('{}')"):
    global t
    m=re.search(pat+r"(['\"])(data:[a-z]+/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+)\1",t);assert m,nm
    f=put(m[2],nm);a=m.start(1);t=t[:a]+wrap.format(f)+t[m.end():]
lift(r"const atriumURI=",'atrium');lift(r"const painting=",'roundtable');lift(r"const MAPS19=",'watermap');lift(r",CHAIR19=",'chair')
SHORE=json.dumps([f for f in files if '/watermap.' in f or '/chair.' in f])
for n in range(3):lift(r'\{w:600,[^{}]*?,src:(?=["\'])','still%d'%n)
a=t.index("\nepi:['");b=t.index(']',a);epi=re.findall(r"'(data:audio/mpeg;base64,[^']+)'",t[a:b]);assert len(epi)==7
t=t[:a]+'\nepi:['+','.join("net127.url('%s')"%put(u,'line%d'%i) for i,u in enumerate(epi))+t[b:]
m=re.search(r"\nhand:'data:font/woff;base64,([A-Za-z0-9+/=]+)'",t);b=base64.b64decode(m[1]);f='media/hand.'+hashlib.sha256(b).hexdigest()[:8]+'.woff';open(S+'/'+f,'wb').write(b);files[f]=len(b);t=t[:m.start()]+"\nhand:net127.url('"+f+"')"+t[m.end():]
# 문장 그림 카드 일곱 장: 간직하기를 누른 사람만 받는다
k=t.index(',CARD=[')+len(',CARD=');cards=re.findall(r"'(data:image/jpeg;base64,[^']+)'",t[k:t.index(']',k)]);assert len(cards)==7
t=t[:k]+json.dumps([put(u,'card-%d'%(i+1)) for i,u in enumerate(cards)])+'.map(net127.url)'+t[t.index(']',k)+1:]
left=[(m.start(),m[1],len(m[2])) for m in re.finditer(r'data:([a-z]+/[a-z0-9.+-]+)(?:;[a-z0-9=-]+)*;base64,([A-Za-z0-9+/=]{4000,})',t)]
print('남겨 둔 것',left);assert all(x[1]=='font/woff' for x in left)

# 3. 링크판 코드
net=open(T+'link_head.js',encoding='utf8').read();net2=open(T+'link_tail.js',encoding='utf8').read().replace('__SHORE__',SHORE).replace('__ROUND__',json.dumps([f for f in files if '/roundtable.' in f]))
rep('\n<script>\n\nconst docs=','\n<script>\n'+net+'\nconst docs=') if '\n<script>\n\nconst docs=' in t else rep('<script>\nconst docs=','<script>\n'+net+'\nconst docs=')
rep("frame.srcdoc=tail121(Sound18.hook(docs[i]),i).replace(","frame.srcdoc=net127.room(tail121(Sound18.hook(docs[i]),i),mode).replace(")
end='\n// 건네받은 문장에서 온 사람은 그 문장이 나온 방으로 바로 들어간다\n'
rep(end,net2+end)
rep("const font=new FontFace('story','url('+media[0]+')');document.fonts.add(font);font.load()","const font=window.font127||new FontFace('story','url('+media[0]+')');if(!window.font127){document.fonts.add(font);font.load()}")

# 4. 머리말: 이름·설명·미리보기 그림·아이콘·글꼴 먼저 받기
TITLE='THE BOARD · 일곱 현인의 서재'
DESC='몸, 마음, 일, 관계, 즐거움, 재정, 성찰. 일곱 현인이 묻고, 나는 천천히 답해 봅니다. 무료이고 가입도 광고도 없어요.'
font=paths[0]
head=f'''<title>{TITLE}</title><meta name=version content="12.10"><meta name=description content="{DESC}">
<link rel=canonical href="{HOME}"><link rel=manifest href=manifest.webmanifest><link rel=icon type=image/png href=icon-192.png><link rel=apple-touch-icon href=icon-180.png><meta name=apple-mobile-web-app-title content="THE BOARD">
<meta property=og:type content=website><meta property=og:locale content=ko_KR><meta property=og:site_name content="THE BOARD"><meta property=og:title content="일곱 현인의 서재"><meta property=og:description content="{DESC}"><meta property=og:url content="{HOME}"><meta property=og:image content="{HOME}og.jpg"><meta property=og:image:width content=1200><meta property=og:image:height content=630><meta name=twitter:card content=summary_large_image>
<script>{{const d=document.documentElement;d.className='w127';const go=()=>d.classList.remove('w127');try{{const f=window.font127=new FontFace('story','url({font})');document.fonts.add(f);f.load().then(go,go)}}catch{{go()}}setTimeout(go,3000)}}</script>'''
rep('<title>THE BOARD 12.10 · 일곱 현인의 서재</title>',head)
CSS='''/* 링크판: 글꼴이 오기 전에는 별만, 오래 걸릴 때만 가는 금색 선 */
.w127 #wait{color:transparent}#wait:before{color:#dfbe83}
#wait .bar127{display:block;width:96px;height:1px;margin:16px auto 0;background:linear-gradient(90deg,#dfbe83 var(--p,0%),#dfbe8338 0);opacity:0;transition:opacity .7s}#wait.slow .bar127{opacity:1}
#wait .late127{display:none;margin-top:22px;font-size:14px;letter-spacing:.02em}#wait.late .late127{display:block}#wait .late127 button{display:block;margin:4px auto 0;color:#f3dca6;font:inherit}
#atriumPhoto:not(.in127),#lens img:not(.in127),#council15 .world:not(.in127),#arc14 .bg14:not(.in127),.plain19 img:not(.in127){visibility:hidden}
</style>
<div id=wait>일곱 현인의 서재<i class=bar127></i><span class=late127>인터넷 연결이 느려요<button onclick="location.reload()">다시 열기</button></span></div>'''
rep('</style>\n<div id=wait>일곱 현인의 서재</div>',CSS)
open(S+'/index.html','w',encoding='utf8').write(t)

# 5. 곁들이는 파일
ver=hashlib.sha256((t+open(T+'sw_src.js',encoding='utf8').read()).encode()).hexdigest()[:8]
sw=open(T+'sw_src.js',encoding='utf8').read().replace('__VER__','12.10-'+ver).replace('__FILES__',json.dumps([f[6:] for f in files],ensure_ascii=False))
open(S+'/sw.js','w',encoding='utf8').write(sw)
json.dump({"name":TITLE,"short_name":"THE BOARD","description":DESC,"start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#060c0b","theme_color":"#060c0b","lang":"ko","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(S+'/manifest.webmanifest','w',encoding='utf8'),ensure_ascii=False)
raw=os.path.getsize(S+'/index.html');gz=len(gzip.compress(t.encode(),6))
print('index',raw,'압축',gz,'| 파일',len(files),round(sum(files.values())/1e6,1),'MB | 판',ver)
