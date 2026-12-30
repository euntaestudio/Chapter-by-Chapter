src=open('/home/claude/cv/v123b/spec.py').read().split("with sync_playwright() as p:")[0].replace('OUT="/home/claude/cv/v123b/out/"','OUT="/home/claude/cv/v136/out/"').replace('"#CFCBC3":"선"','"#47464B":"말씀 먹색","#CFCBC3":"선"')
exec(src)
ROOT.update(contact='#ct',delplan='#cf',recalc='#rcp',cvshow='#cvp',range='#bl',newplan='#inf',backup='#inf',date='#dp',nomain='#vq')
def gaps_(n,d,st):
    y0=st or 59;its=[e for e in d["cl"] if e["t"]>=y0+(1 if st else 0)];C,G=clusters(its,y0,853 if st else d["nav"]);print(n,"GAP",[(round(g,1) if k=="gap" else "x") for a,b,g,k,_,_ in G if g>=3])
_b=build
def build(name,title,d,png,st,xr):
    gaps_(name,d,st);_b(name,title,d,png,st,xr)
def full(pg): pg.set_viewport_size({'width':393,'height':max(852,pg.evaluate("SCR.scrollHeight+document.querySelector('.tabs').offsetHeight"))});pg.wait_for_timeout(700)
def ev(pg,*q):
    for x in q: pg.evaluate(x);pg.wait_for_timeout(700)
with sync_playwright() as p:
    start(p)
    pg=new();run("journey","여정",pg)
    ev(pg,"PACES.forEach(x=>x.main=false);savePaces();QID=null;refQ()");run("nomain","여정 · 대표 플랜 없음",pg)
    pg=new();pg.get_by_text("내 플랜",exact=True).first.click();pg.wait_for_timeout(900);run("myplan","여정 · 내 플랜 창",pg,True)
    pg=new();tab(pg,"책장");run("shelf","책장",pg)
    pg=new();tab(pg,"달력");run("cal","달력",pg)
    pg.locator("text=/^26$/").locator("visible=true").first.click();pg.wait_for_timeout(1200);run("votd","오늘의 말씀",pg,True)
    pg=new();tab(pg,"읽기 계획");run("plan","읽기 계획",pg)
    ev(pg,"document.querySelector('[data-del]').click()");run("delplan","플랜 삭제 창",pg,True)
    pg=new();tab(pg,"읽기 계획");ev(pg,"openRc(PACES[0].id)");run("recalc","다시 계산 창",pg,True)
    pg=new();tab(pg,"읽기 계획");ev(pg,"pnew.click()");run("newplan","새 플랜 안내 창",pg,True)
    pg=new();tab(pg,"읽기 계획");ev(pg,"document.querySelector('[data-edit]').click()","document.getElementById('pt').click()");run("date","날짜 고르기 창",pg,True)
    pg=new();tab(pg,"읽기 계획");ev(pg,"document.querySelector('[data-edit]').click()","openBl()","document.querySelector('#bl [data-g=\"0\"]').click();document.querySelector('#bl [data-g=\"2\"]').click();document.querySelector('#bl [data-g=\"5\"]').click()");run("range","읽을 범위 창",pg,True)
    pg=new();tab(pg,"읽기 계획");ev(pg,"document.querySelector('[data-edit]').click()","document.querySelectorAll('#vf .pr.col')[3].querySelectorAll('button')[2].click()");full(pg);run("planedit","플랜 수정",pg,xr=(34,359))
    pg=new();tab(pg,"설정");full(pg);run("settings","설정",pg)
    for q,n,t in (("openCt()","contact","문의하기 창"),("openCv()","cvshow","책장 장·절 표시 창"),("document.querySelector('[data-rst]').click()","reset","초기화 창")):
        pg=new();tab(pg,"설정");ev(pg,q);run(n,t,pg,True)
    pg=new();ev(pg,"bkPop(false,true)");run("backup","백업 알림 창",pg,True)
    print("errors",errs)
