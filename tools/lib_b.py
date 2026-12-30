import sys,json,datetime
from playwright.sync_api import sync_playwright
U="http://localhost:8811/index.html";errs=[]
# 기준 글자로 잰 글자 상자: 한글 '한', 영문·숫자 'H' (바닥선까지)
JS=r"""(rootSel)=>{
const root=rootSel?document.querySelector(rootSel):document.body;const cv=document.createElement('canvas').getContext('2d'),mc={};
const KS=[...'내플랜창세기읽을말씀오늘날짜로이동기간범위빈도분량순서가고있어요장월년일전체매하루약성경다시계산수정삭제구신진행률책연말계획설요한'],med=a=>a.sort((x,y)=>x-y)[a.length>>1];
const met=(cs,ko)=>{const Z=20,f=`${cs.fontWeight} ${parseFloat(cs.fontSize)*Z}px ${cs.fontFamily}`,k=f+ko;if(mc[k])return mc[k];cv.font=f;const m=cv.measureText('H');let a=m.actualBoundingBoxAscent,d=m.actualBoundingBoxDescent;if(ko){const M=KS.map(c=>cv.measureText(c));a=med(M.map(x=>x.actualBoundingBoxAscent));d=med(M.map(x=>x.actualBoundingBoxDescent))}else d=0;return mc[k]={a:a/Z,d:d/Z,A:m.fontBoundingBoxAscent/Z,D:m.fontBoundingBoxDescent/Z}};
const vis=(el,r)=>{if(!el.checkVisibility({opacityProperty:true,visibilityProperty:true}))return false;const x=Math.min(Math.max(r.x+r.width/2,1),innerWidth-1),y=r.y+r.height/2;if(y<0||y>innerHeight)return false;const t=document.elementFromPoint(x,y);return !!t&&(t===el||el.contains(t)||t.contains(el)||!!t.closest('.top'))};
const out=[];const w=document.createTreeWalker(root,4);let n;
while(n=w.nextNode()){if(!n.data.trim())continue;const el=n.parentElement,g=document.createRange();g.selectNodeContents(n);const rs=[...g.getClientRects()].filter(r=>r.width>1);if(!rs.length||!vis(el,rs[0]))continue;const cs=getComputedStyle(el);
 const lines=[];rs.forEach(r=>{if(!lines.some(q=>Math.abs(q.y-r.y)<3))lines.push(r)});const ko=/[가-힣]/.test(n.data),m=met(cs,ko);
 lines.forEach((r,i)=>{const bl=r.top+(r.height-m.A-m.D)/2+m.A;out.push({k:'t',s:n.data.trim().slice(0,16),l:r.left,r:r.right,t:bl-m.a,b:bl+m.d,bl,fs:parseFloat(cs.fontSize),lh:cs.lineHeight,sel:(el.id?'#'+el.id:'')+(typeof el.className==='string'&&el.className?'.'+el.className.split(' ')[0]:el.tagName.toLowerCase()),ln:i})})}
for(const el of root.querySelectorAll('*')){if(el.closest('svg')&&el.tagName!=='svg'&&el.tagName!=='circle')continue;const r=el.getBoundingClientRect();if(r.width<3||r.height<1)continue;const cs=getComputedStyle(el);const nm=(el.id?'#'+el.id:'')+(typeof el.className==='string'&&el.className?'.'+el.className.split(' ')[0]:el.tagName.toLowerCase());
 if(!vis(el,r))continue;const bt=parseFloat(cs.borderTopWidth)*(cs.borderTopStyle!=='none'),bb=parseFloat(cs.borderBottomWidth)*(cs.borderBottomStyle!=='none'),blw=parseFloat(cs.borderLeftWidth)*(cs.borderLeftStyle!=='none');const tr=c=>c==='transparent'||/, 0\)$/.test(c);
 if(blw&&bt&&bb&&!tr(cs.borderTopColor))out.push({k:'box',s:nm,l:r.left,r:r.right,t:r.top,b:r.bottom});
 else if(!tr(cs.backgroundColor)&&r.height<80&&cs.backgroundColor!==getComputedStyle(document.body).backgroundColor)out.push({k:'bg',s:nm,l:r.left,r:r.right,t:r.top,b:r.bottom});
 else if(cs.boxShadow!=='none'&&r.height<120&&/inset/.test(cs.boxShadow))out.push({k:'box',s:nm,l:r.left,r:r.right,t:r.top,b:r.bottom});
 else{if(bt&&!tr(cs.borderTopColor))out.push({k:'line',s:nm+'↑',l:r.left,r:r.right,t:r.top,b:r.top+bt});if(bb&&!tr(cs.borderBottomColor))out.push({k:'line',s:nm+'↓',l:r.left,r:r.right,t:r.bottom-bb,b:r.bottom})}}
return out}"""
def show(items,x=None,title=''):
    print('==',title);it=sorted(items,key=lambda e:(e['t'],e['l']))
    seen=set()
    for e in it:
        below=[f for f in it if f is not e and f['t']>=e['b']-1 and min(e['r'],f['r'])-max(e['l'],f['l'])>3]
        g=min(below,key=lambda f:f['t']) if below else None
        d=round(g['t']-e['b'],1) if g else None
        key=(e['s'],e['k'],g['s'] if g else '',d)
        if key in seen: continue
        seen.add(key)
        flag='' if d is None or abs(d/5-round(d/5))*5<.35 else ' <<'
        print(f"{e['t']:7.1f}-{e['b']:<7.1f} x{e['l']:.0f}-{e['r']:.0f} {e['k']:4} {e.get('fs','')!s:5}{e['s']:<18} → {(g['s'] if g else '-'):<18} {d}{flag}")
class S:
    def __init__(s,p): s.B=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    def new(s,lang='ko',seed='',h=852,wait=2400):
        c=s.B.new_context(viewport={'width':393,'height':h},is_mobile=True,has_touch=True,device_scale_factor=3,timezone_id="Asia/Seoul",locale="ko-KR",service_workers="block")
        c.add_init_script("""if(!sessionStorage.s){sessionStorage.s=1;localStorage.setItem('bible-tracker-v1',JSON.stringify({0:{0:true,1:true,2:true,3:true,4:true,5:true}}));"""+seed+"}")
        pg=c.new_page();pg.on("pageerror",lambda x:errs.append(str(x)));pg.clock.set_fixed_time(datetime.datetime(2026,12,26,3,0,tzinfo=datetime.timezone.utc))
        pg.goto(U);pg.wait_for_timeout(wait)
        if lang=='en': pg.evaluate("document.querySelector('[data-lang=en]').click()");pg.evaluate("tq.click()");pg.wait_for_timeout(300)
        return pg
