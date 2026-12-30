from playwright.sync_api import sync_playwright
import datetime
errs=[]
def start(p):
    global B
    B=p.chromium.launch(executable_path="/usr/bin/google-chrome")
def new(h=852,two=False):
    c=B.new_context(viewport={'width':393,'height':h},is_mobile=True,has_touch=True,device_scale_factor=3,timezone_id="Asia/Seoul",locale="ko-KR",service_workers="block")
    c.add_init_script("""if(!sessionStorage.s){sessionStorage.s=1;localStorage.setItem('bible-tracker-v1',JSON.stringify({0:{0:true,1:true,2:true,3:true,4:true,5:true}}))}""")
    pg=c.new_page();pg.on("pageerror",lambda x:errs.append(str(x)))
    pg.clock.set_fixed_time(datetime.datetime(2026,12,26,3,0,tzinfo=datetime.timezone.utc))
    pg.goto("http://localhost:8792/index.html");pg.wait_for_timeout(3500)
    return pg
def tab(pg,n): pg.get_by_text(n,exact=True).last.click();pg.wait_for_timeout(900)
