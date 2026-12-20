# 세 화면 크기에서 실제 탭(포인터 이벤트)으로 첫 응답, 메뉴, 삭제 안내 확인
import asyncio,json
from playwright.async_api import async_playwright
async def run(b,w,h):
    ctx=await b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=2)
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:150]));pg.on('dialog',lambda d:asyncio.ensure_future(d.dismiss()))
    await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(2500)
    r={'vp':f'{w}x{h}'}
    await pg.touchscreen.tap(w//2,int(h*.7));await pg.wait_for_timeout(1500);await pg.touchscreen.tap(w//2,int(h*.7));await pg.wait_for_timeout(5500)
    await pg.locator('#door74 button:visible').first.tap();await pg.wait_for_timeout(5500)
    await pg.locator('main button:visible',has_text='앉기').first.tap();await pg.wait_for_timeout(2500)
    m=pg.locator('main button:visible',has_text='만나기')
    if await m.count():await m.first.tap();await pg.wait_for_timeout(3000)
    r['screen_after_sit']=await pg.evaluate('screen')
    for k in range(40):
        ch=pg.locator('main .answers .choice:visible')
        if await ch.count():break
        await pg.touchscreen.tap(w//2,int(h*.45));await pg.wait_for_timeout(900)
    n=await ch.count();boxes=[await ch.nth(i).bounding_box() for i in range(n)]
    r['choices']=n;r['choice_min_h']=round(min(bb['height'] for bb in boxes),1) if boxes else None
    r['choices_inside']=all(bb['y']>=0 and bb['y']+bb['height']<=h and bb['x']>=0 and bb['x']+bb['width']<=w for bb in boxes)
    await pg.screenshot(path=f'/home/claude/qa931/vp_{w}x{h}_choice.jpg',type='jpeg',quality=60)
    if n:
        await ch.first.tap();await pg.wait_for_timeout(1500);r['answered']=await pg.evaluate("Object.keys(S.a).length")
    # 작은 버튼 터치 영역
    r['small_targets']=await pg.evaluate(f"""[...document.querySelectorAll('header button, main button')].filter(x=>x.offsetParent&&getComputedStyle(x).visibility!=='hidden'&&+getComputedStyle(x).opacity>.3).map(x=>{{const b=x.getBoundingClientRect();return [x.getAttribute('aria-label')||x.textContent.trim().slice(0,10),Math.round(b.width),Math.round(b.height)]}}).filter(a=>a[1]<44||a[2]<44)""")
    for _ in range(40):
        if not await pg.evaluate("!!(S.folio64&&S.folio64.breathing)"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(600)
    await pg.locator('header button[aria-label="서재 메뉴"]').tap();await pg.wait_for_timeout(900)
    item=pg.locator('dialog button:visible',has_text='모든 기록 지우기')
    await item.scroll_into_view_if_needed();bb=await item.bounding_box();r['wipe_item_h']=round(bb['height'],1) if bb else None
    await item.tap();await pg.wait_for_timeout(800)
    await pg.screenshot(path=f'/home/claude/qa931/vp_{w}x{h}_wipe.jpg',type='jpeg',quality=60)
    btns=pg.locator('dialog button:visible');r['wipe_buttons']=[t.strip()[:12] for t in await btns.all_inner_texts()]
    await pg.locator('dialog button:visible',has_text='그만두기').tap();await pg.wait_for_timeout(600)
    r['dialog_closed']=not await pg.evaluate("modal.open");r['notes_intact']=await pg.evaluate("Object.keys(S.a).length")
    r['errs']=errs[:3];await ctx.close();return r
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    out=[]
    for w,h in ((320,568),(390,844),(430,932)):
        try:out.append(await run(b,w,h))
        except Exception as e:out.append({'vp':f'{w}x{h}','fail':str(e)[:200]})
        print(json.dumps(out[-1],ensure_ascii=False))
    json.dump(out,open('/home/claude/qa931/vp.json','w'),ensure_ascii=False,indent=1)
    await b.close()
asyncio.run(main())
