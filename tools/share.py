# 건넨 문장의 주소 s/1/ ~ s/7/ 만들기: 문장을 건네받은 사람이 가장 먼저 보는 가벼운 화면
#   python3 tools/share.py .
# 메신저에 뜨는 그림(og.jpg)과 바탕 풍경(scene.jpg)은 저장소에 있는 것을 그대로 쓴다.
# 사람 이름은 적지 않는다. 지어낸 문장이 실제 어록처럼 떠돌지 않도록, 어느 방에서 나온 말인지만 적는다.
import base64,os,subprocess,sys,tempfile
S=sys.argv[1].rstrip('/');HOME='https://cjhcjh090-byte.github.io/the-board/'
AREA=['몸','마음','일','관계','즐거움','재정','성찰']
LINE=[['시작하는 것보다','멈출 자리를 아는 게','훨씬 어렵지요.'],['컨디션이 좋던 날에 세운 법으로','힘겨운 날의 그대를','처벌할 이유는 없다.'],['무엇을 할지 정하는 건,','무엇을 안 할지 정하는 일이다.'],['상대의 기분까지 내 몫으로','떠안지 않아도 됩니다.'],['좋아서 시작한 일에','성적표를 붙이는 순간,','손이 먼저 굳어 버리네.'],['자네가 장부를 펼치거든','자네가 지켜 낸 것도','옆에 써 놓게.'],['자기 삶에 물음을 하나 품고','문을 나서는 사람은,','이미 어제와 다른 사람이거든.']]
FROM='누군가 당신에게 이 문장을 건넸어요';GO='이 문장이 나온 방으로 들어가기　→';WHAT='묻고 답하며 나를 돌아보는 곳이에요.';FREE='무료이고, 가입도 광고도 없어요.'
def body(i):return f'''<main><img src=scene.jpg alt="" width=1080 height=1920><section>
<p>{FROM}</p>
<h1>{'<br>'.join(LINE[i])}</h1>
<p>‘{AREA[i]}’의 방에서</p>
<a href="../../#{i+1}">{GO}</a>
<footer><b>일곱 현인의 서재</b>{WHAT}<br>{FREE}</footer></section></main>'''
# 이 화면들에 쓰인 글자만 담은 글꼴
with tempfile.TemporaryDirectory() as d:
    open(d+'/t','w',encoding='utf8').write(''.join(sorted(set(''.join(body(i) for i in range(7))))))
    subprocess.run(['pyftsubset','/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc','--font-number=1','--text-file='+d+'/t','--flavor=woff','--layout-features=kern,palt','--no-hinting','--desubroutinize','--output-file='+d+'/f'],check=True)
    FONT=base64.b64encode(open(d+'/f','rb').read()).decode()
CSS='''@font-face{font-family:s;src:url(data:font/woff;base64,'''+FONT+''')}
*{box-sizing:border-box;margin:0}html{background:#050403;-webkit-text-size-adjust:100%}
main{position:relative;display:flex;flex-direction:column;justify-content:flex-end;max-width:560px;min-height:100vh;min-height:100svh;margin:auto;overflow:hidden;color:#fff3d6;text-align:center;font-family:s,"Noto Serif KR","Nanum Myeongjo",serif}
img{position:absolute;left:0;top:0;width:100%;height:78%;object-fit:cover;object-position:50% 34%;-webkit-mask:linear-gradient(#000 52%,transparent);mask:linear-gradient(#000 52%,transparent)}
section{position:relative;padding:13vh 18px max(26px,env(safe-area-inset-bottom));animation:in 1.1s ease both}@keyframes in{from{opacity:0}}
section:before{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(transparent,#050403b0 27%,#050403e0 55%,#050403)}
p{font-size:15px;line-height:1.7;letter-spacing:.04em;color:#e6c48a;text-shadow:0 0 10px #000}
h1{margin:14px 0 16px;font-size:clamp(18px,5.95vw,29px);font-weight:400;line-height:1.66;letter-spacing:-.005em;text-shadow:0 0 26px #ffcb7a4d,0 2px 14px #000,0 0 5px #000}
a{display:inline-block;margin:26px 0 30px;padding:17px 10px;color:#ffe9bd;font-size:clamp(15px,4.4vw,17px);line-height:1.4;letter-spacing:.03em;white-space:nowrap;text-decoration:none;border-bottom:1px solid;border-image:linear-gradient(90deg,transparent,#e2bd78,transparent) 1}
a:focus-visible{outline:1px solid #e2bd78;outline-offset:4px}
footer{font-size:13.5px;line-height:1.75;letter-spacing:.02em;color:#b9a679}b{display:block;margin-bottom:3px;font-weight:400;font-size:15px;letter-spacing:.1em;color:#e2c891}
@media(max-height:600px){section{padding-bottom:max(16px,env(safe-area-inset-bottom))}a{margin:16px 0 18px}h1{margin:8px 0 10px;line-height:1.55}}@media(max-height:460px){img{height:100%}section{padding-top:16px}a{margin:4px 0 12px;padding:12px 10px}p{font-size:14px}footer{font-size:12.5px;line-height:1.55}footer b{margin:0}}
@media(prefers-reduced-motion:reduce){section{animation:none}}'''
for i in range(7):
    u=f'{HOME}s/{i+1}/';title=f'일곱 현인의 서재 · ‘{AREA[i]}’의 방에서';desc=WHAT+' '+FREE
    h=f'''<!doctype html>
<html lang=ko><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name=theme-color content="#050403">
<title>{title}</title><meta name=description content="{desc}"><link rel=canonical href="{u}"><link rel=icon type=image/png href=../../icon-192.png>
<meta property=og:type content=website><meta property=og:locale content=ko_KR><meta property=og:site_name content="THE BOARD"><meta property=og:title content="{title}"><meta property=og:description content="{desc}"><meta property=og:url content="{u}"><meta property=og:image content="{u}og.jpg"><meta property=og:image:width content=1200><meta property=og:image:height content=630><meta property=og:image:alt content="{' '.join(LINE[i])}"><meta name=twitter:card content=summary_large_image>
<style>{CSS}</style>
{body(i)}
<script>addEventListener('load',()=>setTimeout(()=>{{if(!navigator.connection?.saveData)fetch('../../',{{priority:'low'}}).catch(()=>{{}})}},1200)) // 문장을 읽는 동안 서재의 화면을 미리 받아 둔다</script>
</html>
'''
    os.makedirs(f'{S}/s/{i+1}',exist_ok=True);open(f'{S}/s/{i+1}/index.html','w',encoding='utf8').write(h)
print('s/',len(h),'글꼴',len(FONT))
