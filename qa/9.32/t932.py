# Codex 추가 결함 3건 재현·확인 (가상 데이터)
import asyncio,sys,json
from playwright.async_api import async_playwright
URL=sys.argv[1];OUT=sys.argv[2]
async def page(b,accept=True):
    ctx=await b.new_context(viewport={'width':390,'height':844});pg=await ctx.new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]));pg.on('console',lambda m:m.type=='error' and errs.append('c:'+m.text[:160]))
    pg.on('dialog',lambda d:asyncio.ensure_future(d.accept() if accept else d.dismiss()))
    await pg.goto(URL);await pg.wait_for_timeout(1500);return ctx,pg,errs
FILL35="for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=(i*3+j)%4"
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    # 1 완료 시 평가 이력
    ctx,pg,errs=await page(b)
    await pg.evaluate("(()=>{document.getElementById('door74')?.remove();welcome();begin();S.history=[];"+FILL35+";S.i=6;S.started=true;save()})()")
    R['1a_finishSoc_double']=await pg.evaluate("""(async()=>{S.folio64={pc:0,deep:false,sage:6,epi73:true};finishSoc647('mirror');S.folio64={pc:0,deep:false,sage:6,epi73:true};finishSoc647('mirror');await new Promise(r=>setTimeout(r,800));return {done:S.done,history:S.history.length}})()""")
    await pg.reload();await pg.wait_for_timeout(1500)
    R['1b_after_reload']=await pg.evaluate("({done:S.done,history:S.history.length,same:S.history[0]&&JSON.stringify(S.history[0].a)===JSON.stringify(S.a)})")
    R['1c_revisit_no_dup']=await pg.evaluate("""(()=>{document.getElementById('door74')?.remove();S.revisit=true;S.i=6;S.mode='story';finish();S.revisit=false;S.mode='deep';finish();S.mode='story';return S.history.length})()""")
    await pg.evaluate("resetFromStart962()");await pg.wait_for_timeout(2500)
    R['1d_after_reset']=await pg.evaluate("({done:S.done,answers:Object.keys(S.a).length,history:S.history.length,archived:(S.archived962||[]).length})")
    await pg.evaluate("document.getElementById('door74')?.remove();archive()");await pg.wait_for_timeout(500)
    R['1e_archive_buttons']=await pg.evaluate("[...modal.querySelectorAll('button')].map(x=>x.textContent).filter(t=>/점|응답/.test(t))")
    try:
        await pg.evaluate("past(0)");await pg.wait_for_timeout(500)
        R['1f_past_view']=await pg.evaluate("(modal.querySelector('p')||{}).textContent?.slice(0,80)")
    except Exception as e:R['1f_past_view']='ERR '+str(e)[:80]
    R['1_errs']=errs[:];await ctx.close()
    # 1g finish() 경로(소크라테스 S.i=6에서 leave64(false))도 한 번만
    ctx,pg,errs=await page(b)
    R['1g_finish_path']=await pg.evaluate("(()=>{document.getElementById('door74')?.remove();welcome();begin();S.history=[];"+FILL35+";S.i=6;S.mode='story';S.revisit=false;S.folio64={pc:0,deep:false,sage:6};leave64(false);const n1=S.history.length;S.folio64={pc:0,deep:false,sage:6};leave64(false);return [n1,S.history.length]})()")
    R['1i_script_end_path']=await pg.evaluate("(()=>{document.getElementById('door74')?.remove();S.done=false;S.history=[];S.jid962=undefined;"+FILL35+";S.i=6;S.mode='story';S.revisit=false;open64(false,6);skipEntry71();S.folio64.pc=list64().length;play64();const n1=S.history.length;return [n1,S.done]})()")
    # 1h 이전 버전에서 완료만 표시되고 이력이 없던 기록 → 처음부터 다시하기
    await pg.evaluate("(()=>{"+FILL35+";S.done=true;S.history=[];save()})()")
    await pg.evaluate("resetFromStart962()");await pg.wait_for_timeout(2500)
    R['1h_legacy_done_reset']=await pg.evaluate("({history:S.history.length,answers:Object.keys(S.a).length})")
    R['1gh_errs']=errs[:];await ctx.close()
    # 2 동점 해석: 화면·상세·프롬프트
    cases={'all2':"for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=2",
           'all3':"for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=3",
           'partial_lo_mind_rel':"for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=2;for(let j=1;j<=5;j++){S.a['1-'+j]=1;S.a['3-'+j]=1}",
           'partial_hi_work_money':"for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=2;for(let j=1;j<=5;j++){S.a['2-'+j]=3;S.a['5-'+j]=3;S.a['0-'+j]=1}",
           'single_body':"for(let j=1;j<=5;j++)S.a['0-'+j]=1",
           'none':""}
    for name,setup in cases.items():
        ctx,pg,errs=await page(b)
        r=await pg.evaluate("(()=>{document.getElementById('door74')?.remove();welcome();begin();S.a={};"+setup+";S.done=true;S.i=6;S.well66={mode:'balanced',deep:true,notes:true,pattern:true,focus:'top3'}"
            ";const p=mirrorPattern65(S.a);const t=buildPrompt66();const k=t.indexOf('# 영역별 응답');return {tag:p.tag,lead:p.lead,insight:insight(S.a),cross:crossInsight65(p,S.a),focusHead:(t.slice(k).split('\\n')[0]),focusAreas:(t.match(/^## .+$/mg)||[]).map(x=>x.split(' (')[0].slice(3))}})()")
        await pg.evaluate("mirror()");await pg.wait_for_timeout(2200)
        r['screen']=await pg.evaluate("({cap:(document.querySelector('.cap112')||{}).textContent||null,quotes:[...document.querySelectorAll('.m65-quote strong')].map(x=>x.textContent),story:(document.querySelector('.m65-card p')||{}).textContent||null})")
        r['errs']=errs[:];R['2_'+name]=r;await ctx.close()
    # 3 심층·노트 제외
    ctx,pg,errs=await page(b)
    R['3_deep_off']=await pg.evaluate("""(()=>{document.getElementById('door74')?.remove();welcome();begin();for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=(i+j)%4
      S.a['1-8']=1;S.a['1-8n']=0;S.notes=[{w:'도움받을 곳',t:'가상 연락처 메모',date:'x'}]
      const o=wellOpts66();o.deep=false;o.notes=true;const off=buildPrompt66();o.deep=true;const on=buildPrompt66();o.notes=false;const noNotes=buildPrompt66();o.notes=true
      return {deepOff_has_calm:off.includes('고요함의 체감'),deepOff_deepLines:(off.match(/\\[심층\\]/g)||[]).length,deepOn_has_calm:on.includes('고요함의 체감'),deepOn_deepLines:(on.match(/\\[심층\\]/g)||[]).length,notesOff_has_note:noNotes.includes('가상 연락처 메모'),notesOn_has_note:off.includes('가상 연락처 메모')}})()""")
    R['3_errs']=errs[:];await ctx.close()
    await b.close()
  json.dump(R,open(OUT,'w'),ensure_ascii=False,indent=1)
  for k,v in R.items():print(k,':',json.dumps(v,ensure_ascii=False)[:700])
asyncio.run(main())
