# 9.31 결함 3건 재현·확인 (가상 데이터만 사용)
import asyncio,sys,json
from playwright.async_api import async_playwright
URL=sys.argv[1];OUT=sys.argv[2]
FILL="""(()=>{document.getElementById('door74')?.remove();welcome();begin()
  for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=(i+j)%4})()"""
async def page(b):
    ctx=await b.new_context(viewport={'width':390,'height':844});pg=await ctx.new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]));pg.on('console',lambda m:m.type=='error' and errs.append('c:'+m.text[:160]))
    pg.on('dialog',lambda d:asyncio.ensure_future(d.accept()))
    await pg.goto(URL);await pg.wait_for_timeout(1500);return ctx,pg,errs
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    # A 지혜의 샘 심층
    ctx,pg,errs=await page(b)
    await pg.evaluate(FILL)
    R['A_davinci']=await pg.evaluate("""(()=>{Object.assign(S.a,{'4-6':0,'4-32':1,'4-33':2,'4-34':2,'4-35':0})
      S.well66={mode:'balanced',deep:true,notes:true,pattern:true,focus:'all'}
      const t=buildPrompt66();const i=t.indexOf('## 즐거움');const j=t.indexOf('## ',i+5);return t.slice(i,j).trim().split('\\n').filter(l=>l.includes('심층')||l.includes('↳'))})()""")
    R['A_deep_off']=await pg.evaluate("""(()=>{S.well66.deep=false;const t=buildPrompt66();S.well66.deep=true;return (t.match(/심층\\]/g)||[]).length})()""")
    R['A_followup']=await pg.evaluate("""(()=>{Object.assign(S.a,{'4-32':0,'4-32n':1});const t=buildPrompt66();const i=t.indexOf('## 즐거움');const j=t.indexOf('## ',i+5);return t.slice(i,j).split('\\n').filter(l=>l.includes('전화기')||l.includes('↳'))})()""")
    R['A_oldsave_out_of_range']=await pg.evaluate("""(()=>{Object.assign(S.a,{'4-33':9});const t=buildPrompt66();return /셈부터/.test(t)})()""")
    R['A_stale_cleared_on_new_deep_visit']=await pg.evaluate("""(()=>{S.a['4-34']=2;visit(4,true);const r=['4-32','4-33','4-34','4-35','4-32n'].map(k=>S.a[k]);S.folio64=null;return r})()""")
    R['A_scored_kept_after_deep_visit']=await pg.evaluate("""[1,2,3,4,5].map(j=>S.a['4-'+j])""")
    R['A_errs']=errs[:]
    await ctx.close()
    # B 삶의 거울 순위
    for name,setup in [('all2',"for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=2"),('only_body',"S.a={};for(let j=1;j<=5;j++)S.a['0-'+j]=1"),('partial_tie',"for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=2;for(let j=1;j<=5;j++){S.a['1-'+j]=1;S.a['3-'+j]=1;S.a['5-'+j]=3}")]:
        ctx,pg,errs=await page(b)
        await pg.evaluate("(()=>{document.getElementById('door74')?.remove();welcome();begin();S.a={};"+setup+";S.done=true;S.i=6;mirror()})()")
        await pg.wait_for_timeout(2500)
        R['B_'+name]=await pg.evaluate("""(()=>({cap:(document.querySelector('.cap112')||{}).textContent||null,badge:(document.querySelector('.m65-badge')||{}).textContent||null,
          quotes:[...document.querySelectorAll('.m65-quote strong')].map(x=>x.textContent),rings:document.querySelectorAll('.ring112').length,here:document.querySelectorAll('.here112').length,
          step:!!document.querySelector('.step112'),lead:(mirrorPattern65(S.a)||{}).lead,score:scores(S.a)}))()""")
        R['B_'+name+'_errs']=errs[:]
        await ctx.close()
    # C 처음부터 다시하기
    ctx,pg,errs=await page(b)
    await pg.evaluate(FILL)
    await pg.evaluate("""(()=>{S.notes=[{w:'나',t:'가상 노트 한 줄',date:'2026.12.01'}];S.history=[{date:'2026.11.01',a:{'0-1':1}}];S.size=1.12;save()
      localStorage.setItem('boardgame-other','keep-me');localStorage.setItem('other-app','keep-me-too');localStorage.setItem('board6.3',JSON.stringify({a:{'0-1':3},notes:[{t:'옛 버전 노트'}]}))})()""")
    R['C_before']=await pg.evaluate("Object.keys(localStorage).sort()")
    await pg.evaluate("resetFromStart962()")
    await pg.wait_for_timeout(3000)
    R['C_after_keys']=await pg.evaluate("Object.keys(localStorage).sort()")
    R['C_after_state']=await pg.evaluate("({notes:(S.notes||[]).map(n=>n.t),history:(S.history||[]).length,archived:(S.archived962||[]).length,answers:Object.keys(S.a||{}).length,size:S.size,started:S.started})")
    R['C_errs']=errs[:]
    await ctx.close()
    await b.close()
  json.dump(R,open(OUT,'w'),ensure_ascii=False,indent=1)
  for k,v in R.items():print(k,':',json.dumps(v,ensure_ascii=False)[:600])
asyncio.run(main())
