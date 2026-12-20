# 9.31 의뢰서 검증 항목 (가상 데이터)
import asyncio,json,random,shutil,os
from playwright.async_api import async_playwright
NEW='http://localhost:8765/index.html';OLD='http://localhost:8766/index.html';SW='http://localhost:8767/index.html'
R={}
async def mk(b,vp=(390,844),url=NEW,accept=True):
    ctx=await b.new_context(viewport={'width':vp[0],'height':vp[1]},accept_downloads=True);pg=await ctx.new_page()
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]));pg.on('console',lambda m:m.type=='error' and errs.append('c:'+m.text[:160]))
    pg.on('dialog',lambda d:asyncio.ensure_future(d.accept() if accept else d.dismiss()))
    await pg.goto(url);await pg.wait_for_timeout(1500);return ctx,pg,errs
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    # 1 점수 전후 동일성: 무작위 가상 응답 200세트
    random.seed(7);sets=[{f'{i}-{j}':random.choice([0,1,2,3,None]) for i in range(7) for j in range(1,6)} for _ in range(200)]
    sets=[{k:v for k,v in s.items() if v is not None} for s in sets]
    res=[]
    for url in (OLD,NEW):
        ctx,pg,errs=await mk(b,url=url)
        res.append(await pg.evaluate("ss=>ss.map(a=>JSON.stringify(scores(a)))",sets));await ctx.close()
    R['1_scores_identical_200']=res[0]==res[1]
    # 2 답 바꾸기(직전 대답 바꾸기)와 후속 키 정리
    ctx,pg,errs=await mk(b)
    R['2_change_answer']=await pg.evaluate("""(async()=>{document.getElementById('door74')?.remove();welcome();begin();skipEntry71()
      Object.assign(S,{i:4,j:0,mode:'story',phase:'q',part:0});open64(true,4);skipEntry71();render()
      const L=list64();const k=L.findIndex(e=>e.options&&e.j===32);S.folio64.pc=k;document.documentElement.classList.remove('cine-wait');play64()
      await new Promise(r=>setTimeout(r,800));reply64(0);await new Promise(r=>setTimeout(r,9000))
      let n=list64()[S.folio64.pc];let guard=0;while(n&&!(n.options&&n.j==='32n')&&guard++<10){if(typeof next==='function')next();await new Promise(r=>setTimeout(r,300));n=list64()[S.folio64.pc]}
      if(n&&n.options)reply64(1);await new Promise(r=>setTimeout(r,9000))
      const before={a32:S.a['4-32'],a32n:S.a['4-32n']}
      S.folio64.pc=k;S.folio64.breathing=false;play64();await new Promise(r=>setTimeout(r,800));reply64(1);await new Promise(r=>setTimeout(r,9000))
      const after={a32:S.a['4-32'],a32n:S.a['4-32n']}
      const t=buildPrompt66();const i=t.indexOf('## 즐거움');const j=t.indexOf('## ',i+5)
      return {before,after,lines:t.slice(i,j).split('\\n').filter(l=>l.includes('전화기')||l.includes('↳'))}})()""")
    R['2_errs']=errs[:];await ctx.close()
    # 3 미리보기 = 복사본, 심층·노트 끄기
    ctx,pg,errs=await mk(b)
    await pg.evaluate("""(()=>{document.getElementById('door74')?.remove();welcome();begin();for(let i=0;i<7;i++)for(let j=1;j<=5;j++)S.a[i+'-'+j]=(i+j)%4
      Object.assign(S.a,{'4-32':1,'4-33':2});S.notes=[{w:'나',t:'가상 노트 문장',date:'2026.12.01'}];S.done=true
      window.__copied=null;navigator.clipboard.writeText=async t=>{window.__copied=t};renderDraft66()})()""")
    await pg.wait_for_timeout(600)
    out={}
    for label,chip in (('all_on',None),('deep_off','심층 대화'),('notes_off','지혜 노트')):
        if chip:
            await pg.evaluate("c=>{const b=[...modal.querySelectorAll('.w66-chip')].find(x=>x.textContent.includes(c));b.click()}",chip);await pg.wait_for_timeout(500)
        prev=await pg.evaluate("$('#draft').value")
        await pg.evaluate("copyText()");await pg.wait_for_timeout(400)
        cp=await pg.evaluate("window.__copied")
        out[label]={'same':prev==cp,'deep_lines':prev.count('[심층]'),'note_in':'가상 노트 문장' in prev}
        await pg.evaluate("renderDraft66()");await pg.wait_for_timeout(400)
    R['3_preview_vs_copy']=out;R['3_errs']=errs[:];await ctx.close()
    # 4 백업 → 복원
    ctx,pg,errs=await mk(b)
    await pg.evaluate("""(()=>{document.getElementById('door74')?.remove();welcome();begin();S.a={'0-1':2,'0-2':1};S.notes=[{w:'나',t:'백업 노트',date:'2026.12.01'}];S.archived962=[{date:'2026.11.30',a:{'1-1':3}}];save()})()""")
    async with pg.expect_download() as dl:await pg.evaluate("backup()")
    d=await dl.value;path='/tmp/qa931_backup.json';await d.save_as(path)
    await pg.evaluate("S.a={};S.notes=[];S.archived962=[];save()")
    async with pg.expect_file_chooser() as fc:await pg.evaluate("restore()")
    f=await fc.value;await f.set_files(path);await pg.wait_for_timeout(1500)
    R['4_backup_restore']=await pg.evaluate("({a:S.a,notes:S.notes.map(n=>n.t),archived:(S.archived962||[]).length})")
    R['4_errs']=errs[:];await ctx.close()
    # 5 모든 기록 지우기: 취소 두 번(시트에서 그만두기, 확인창 취소) → 그대로 / 실제 삭제 → 앱 키만
    for acc,label in ((False,'5_wipe_cancel'),(True,'5_wipe_do')):
        ctx,pg,errs=await mk(b,accept=acc)
        await pg.evaluate("""(()=>{document.getElementById('door74')?.remove();welcome();begin();S.notes=[{w:'나',t:'지울 노트',date:'x'}];save()
          localStorage.setItem('boardgame-other','keep');localStorage.setItem('other-app','keep');localStorage.setItem('board6.3','{"a":{"0-1":3}}');localStorage.setItem('tb_lite126','1')})()""")
        await pg.evaluate("menu()");await pg.wait_for_timeout(500)
        await pg.evaluate("[...modal.querySelectorAll('button')].find(x=>x.textContent.includes('모든 기록 지우기')).click()");await pg.wait_for_timeout(500)
        if not acc:
            await pg.evaluate("[...modal.querySelectorAll('button')].find(x=>x.textContent.includes('그만두기')).click()");await pg.wait_for_timeout(300)
            await pg.evaluate("wipeAll962()");await pg.wait_for_timeout(300)
        await pg.evaluate("[...modal.querySelectorAll('button')].find(x=>x.textContent.includes('백업 없이')).click()");await pg.wait_for_timeout(2500)
        R[label]=await pg.evaluate("({keys:Object.keys(localStorage).sort(),notes:(S.notes||[]).map(n=>n.t)})")
        R[label+'_errs']=errs[:];await ctx.close()
    # 6 처음부터 다시하기: 취소 → 그대로, 수락 → 보관 후 입장 의식부터
    for acc,label in ((False,'6_reset_cancel'),(True,'6_reset_do')):
        ctx,pg,errs=await mk(b,accept=acc)
        await pg.evaluate("""(()=>{document.getElementById('door74')?.remove();welcome();begin();S.a={'0-1':2,'0-2':3,'1-1':1};S.i=1;S.started=true;S.notes=[{w:'나',t:'남을 노트',date:'x'}];S.history=[{date:'d',a:{'0-1':1}}];S.size=1.24;save()})()""")
        await pg.evaluate("resetFromStart962()");await pg.wait_for_timeout(3000)
        R[label]=await pg.evaluate("({answers:Object.keys(S.a).length,i:S.i,started:S.started,notes:S.notes.length,history:S.history.length,archived:(S.archived962||[]).length,size:S.size,door:!!document.querySelector('#door74'),doorFirst:!!document.querySelector('#door74.first')})")
        if acc:
            await pg.evaluate("document.getElementById('door74')?.remove();archive()");await pg.wait_for_timeout(500)
            R['6_archive_list']=await pg.evaluate("[...modal.querySelectorAll('button')].map(x=>x.textContent).filter(t=>t.includes('/ 35'))")
        R[label+'_errs']=errs[:];await ctx.close()
    # 7 구버전 키만 있을 때 자동 복원 (이전 동작 유지)
    ctx,pg,errs=await mk(b)
    await pg.evaluate("localStorage.clear();localStorage.setItem('board6.4.3',JSON.stringify({a:{'2-1':3},notes:[{w:'나',t:'옛 노트',date:'x'}],history:[],started:true,i:2}))")
    await pg.reload();await pg.wait_for_timeout(1500)
    R['7_old_key_autorestore']=await pg.evaluate("({a:S.a,notes:S.notes.map(n=>n.t),i:S.i})")
    R['7_errs']=errs[:];await ctx.close()
    # 8 서비스 워커 업데이트: 9.30으로 연 뒤 파일만 9.31로 바꾸고 다시 열기
    ctx,pg,errs=await mk(b,url=SW)
    await pg.wait_for_timeout(2500)
    v0=await pg.evaluate("[window.VER126,!!navigator.serviceWorker.controller]")
    shutil.rmtree('/tmp/swdir/assets');[os.remove('/tmp/swdir/'+f) for f in os.listdir('/tmp/swdir')]
    for f in os.listdir('/home/claude/site'):
        s='/home/claude/site/'+f
        (shutil.copytree if os.path.isdir(s) else shutil.copy)(s,'/tmp/swdir/'+f)
    await pg.reload();await pg.wait_for_timeout(2500);v1=await pg.evaluate("window.VER126")
    await pg.reload();await pg.wait_for_timeout(2500);v2=await pg.evaluate("window.VER126")
    R['8_sw_update']={'first':v0,'reload1':v1,'reload2':v2}
    R['8_errs']=errs[:];await ctx.close()
    await b.close()
  json.dump(R,open('/home/claude/qa931/full.json','w'),ensure_ascii=False,indent=1)
  for k,v in R.items():print(k,':',json.dumps(v,ensure_ascii=False)[:500])
asyncio.run(main())
