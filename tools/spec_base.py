exec(open('/home/claude/cv/lib.py').read())
import html,re
from PIL import Image
OUT="/home/claude/cv/v123b/out/"
import sys;sys.path.insert(0,"/home/claude/cv/v123b")
from cl import clusters,v5
import re as _r
CJS=_r.search(r'JS=r"""(.*?)"""',open("/home/claude/cv/v123b/lib.py").read(),_r.S).group(1)
JS=r"""()=>{
const vis=(el,r)=>{if(!el.checkVisibility({opacityProperty:true,visibilityProperty:true}))return false;
 const x=Math.min(Math.max(r.x+r.width/2,1),innerWidth-1),y=r.y+r.height/2;if(y<0||y>innerHeight||r.x+r.width/2<0||r.x+r.width/2>innerWidth)return false;
 const t=document.elementFromPoint(x,y);return !!t&&(t===el||el.contains(t)||t.contains(el))};
const texts=[],boxes=[];
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const s=n.textContent.trim();if(!s)continue;const el=n.parentElement;const g=document.createRange();g.selectNodeContents(n);const r=g.getBoundingClientRect();
 if(r.width<2||r.height<2||!vis(el,r))continue;const c=getComputedStyle(el);
 texts.push({s,x:r.x,y:r.y,w:r.width,h:r.height,ff:c.fontFamily,fs:parseFloat(c.fontSize),fw:+c.fontWeight,lh:c.lineHeight,ls:c.letterSpacing,col:c.color})}
for(const el of document.querySelectorAll('body *')){const r=el.getBoundingClientRect();if(r.width<8||r.height<2||r.width>400||r.height>120||el.closest('svg'))continue;const c=getComputedStyle(el);
 const bg=c.backgroundColor!=='rgba(0, 0, 0, 0)',b=['Top','Right','Bottom','Left'].map(k=>parseFloat(c['border'+k+'Width'])&&c['border'+k+'Style']!=='none'?parseFloat(c['border'+k+'Width']):0);
 if(!bg&&!b.some(x=>x))continue;if(!vis(el,r))continue;
 const line=r.height<=2||(b.filter(x=>x).length===1&&!bg);
 boxes.push({x:r.x,y:r.y,w:r.width,h:r.height,line,side:b[0]?'Top':'Bottom',rad:c.borderTopLeftRadius,b:Math.max(...b),bc:c['border'+(b[0]?'Top':b[2]?'Bottom':'Left')+'Color'],bg:bg?c.backgroundColor:''})}
let nav=[...document.querySelectorAll('body *')].filter(e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return c.position==='fixed'&&r.width>380&&r.height>45&&r.height<100&&r.bottom>innerHeight-2}).map(e=>e.getBoundingClientRect().top);
return {texts,boxes,nav:nav[0]||innerHeight,H:innerHeight}}"""
def hx(c):
    m=re.findall(r"[\d.]+",c)
    if not m:return c
    r,g,b=[int(float(v)) for v in m[:3]];a=float(m[3]) if len(m)>3 else 1
    h="#%02X%02X%02X"%(r,g,b)
    names={"#1D1D1F":"먹색","#6B6A6F":"회색","#2F5D50":"딥그린","#8C2333":"버건디","#F7F6F3":"바탕","#FFFFFF":"흰색","#CFCBC3":"선","#E6E4DF":"연한 선","#3A3A3C":"연한 먹색"}
    return names.get(h,h)+" "+h+("" if a==1 else f" {int(a*100)}%")
def num(v):
    return str(int(v)) if abs(v-round(v))<0.05 else f"{v:.1f}"
def fontname(t):
    ko=bool(re.search("[가-힣ㄱ-ㅎ]",t['s']));other=bool(re.search("[A-Za-z0-9]",t['s']))
    st=t['ff'];k="고운바탕" if "Batang" in st and ("Dodum" not in st or st.index("Batang")<st.index("Dodum")) else "고운돋움"
    lora="Lora" in st
    l=[]
    if other or not ko: l.append("Lora" if lora else "D" if "Dodum" in st else "B" if "Batang" in st else st.split(",")[0].strip('"'))
    if ko: l.append(k)
    return " + ".join(l)
def lhv(t):
    if t['lh']=='normal': return "기본값",True
    v=float(t['lh'][:-2])/t['fs'];r=round(v*100)/100
    ok=any(abs(r-s)<0.02 for s in (1.2,1.5,1.8,2.0))
    return f"{r:g} ({num(float(t['lh'][:-2]))})",not ok
def ink(png,x0,x1,y0,y1):
    im=Image.open(png).convert('RGB').resize((393,Image.open(png).height//3),Image.BOX)
    px=im.load();bands=[];cur=None
    for y in range(int(y0),int(min(y1,im.height))):
        row=[px[x,y] for x in range(x0,x1)];bg=px[x0,y]
        on=any(sum(abs(a-b) for a,b in zip(p,bg))>10 for p in row)
        if on and cur is None:cur=y
        if not on and cur is not None:bands.append((cur,y));cur=None
    if cur is not None:bands.append((cur,int(min(y1,im.height))))
    return bands
def fonts():
    css=""
    for f in ["lora","gowun-dodum","gowun-batang"]:
        css+=f'<link rel="stylesheet" href="/fonts/{f}/{f}.css">'
    return css
def build(name,title,d,png,sheettop,xr):
    texts,boxes=d['texts'],d['boxes']
    im=Image.open(png);H=im.height//3
    im.save(f"/tmp/sB/_spec/{name}-s.png")
    nav=H if sheettop else (d['nav'] if d['nav']<H else H)
    y0=sheettop if sheettop else 59
    if sheettop: texts=[t for t in texts if t['y']>=sheettop];boxes=[b for b in boxes if b['y']>=sheettop-1 and b['w']<393]
    its=d['cl']
    if sheettop: its=[e for e in its if e['t']>=sheettop+1]
    C,G=clusters(its,y0,nav if nav<H else H)
    gaps=[(a,b,str(v5(g)) if k=='gap' else '×'+k.split()[1]) for a,b,g,k,_,_ in G if g>=3 and g<=55]
    if C: gaps=[(y0,C[0]['t'],str(v5(C[0]['t']-y0)))]+gaps
    if C and sheettop: gaps.append((C[-1]['b'],H,str(v5(H-C[-1]['b']))))
    groups={}
    for t in sorted(texts,key=lambda t:(t['y'],t['x'])):
        tab_=t['y']>=nav-1
        k=(fontname(t),t['fs'],t['fw'],lhv(t),t['ls'],t['col'],tab_)
        g=groups.setdefault(k,{'first':t,'s':[],'n':0});g['n']+=1
        if t['s'] not in g['s'] and len(g['s'])<3:g['s'].append(t['s'][:14])
    # merge groups that differ only by script mix
    mg={}
    for k,g in groups.items():
        kk=k[1:]
        if kk in mg:
            m=mg[kk];m['n']+=g['n'];m['fonts']|=set(k[0].split(" + "));m['s']=(m['s']+g['s'])[:3]
        else: mg[kk]=dict(g,fonts=set(k[0].split(" + ")))
    rows="";marks=""
    for i,(k,g) in enumerate(mg.items(),1):
        fs,fw,(lh,bad),ls,col,tab_=k
        f=g['first'];ls2="0" if ls=="normal" else num(float(ls[:-2]))
        fo=g['fonts'];nl=fo&{"D"};fo=set("고운돋움" if x=="D" else "고운바탕" if x=="B" else x for x in fo)
        fl=" + ".join(sorted(fo,key=lambda x:x!="Lora"))+(" <span class=bad>(숫자·영문도)</span>" if nl else "")
        rows+=f"<tr><td><b>{i}</b></td><td class=s>{html.escape(' / '.join(g['s']))}{' <i>×%d</i>'%g['n'] if g['n']>1 else ''}{' <i>(하단 탭)</i>' if tab_ else ''}</td><td>{fl}</td><td class=c>{num(fs)}</td><td class=c>{fw}</td><td class='c{' bad' if bad else ''}'>{lh}</td><td class=c>{ls2}</td><td>{hx(col)}</td></tr>"
        marks+=f"<div class=m style='left:{max(0,f['x']-13):.0f}px;top:{f['y']-6:.0f}px'>{i}</div>"
    bx={};ln={}
    for b in boxes:
        for q in ('bg','bc'):
            if re.search(r",\s*0\)$",b[q]) and b[q].startswith('rgba'): b[q]='';  
        if not b['bg'] and (not b['b'] or not b['bc']): continue
        if b['line']: ln.setdefault((round(b['w']),num(b['h'] if b['h']<=2 else b['b']),hx(b['bc'] if b['b'] else b['bg'])),[]).append(b)
        else:
            if b['w']>=392: continue
            bx.setdefault((round(b['w'],1),round(b['h'],1),b['rad'],b['b'],hx(b['bc']) if b['b'] else '',hx(b['bg']) if b['bg'] else ''),[]).append(b)
    brows=""
    for (w,h,rad,bw,bc,bg),l in bx.items():
        brows+=f"<tr><td>상자{' ×%d'%len(l) if len(l)>1 else ''}</td><td class=c>{num(w)} × {num(h)}</td><td class=c>{rad.replace('px','')}</td><td>{num(bw)+' · '+bc if bw else '없음'}</td><td>{bg or '없음'}</td></tr>"
    for (w,h,c),l in ln.items():
        brows+=f"<tr><td>선·막대{' ×%d'%len(l) if len(l)>1 else ''}</td><td class=c>{w} × {h}</td><td class=c></td><td></td><td>{c}</td></tr>"
    gm=""
    for a,b,lab in gaps:
        col=" style='color:#6B6A6F'" if lab[0]=='×' else ''
        gm+=f"<div class=g style='top:{a:.1f}px;height:{b-a:.1f}px{';border-color:#6B6A6F' if lab[0]=='×' else ''}'></div><div class=gl style='top:{(a+b)/2-8:.0f}px{';color:#6B6A6F;font-weight:400' if lab[0]=='×' else ''}'>{lab}</div>"
    px=Image.open(png).convert('RGB').resize((393,H),Image.BOX)
    boxes_=[]
    for t in texts:
        if t['y']>=nav-1: continue
        x0,x1=max(0,int(t['x'])),min(393,int(t['x']+t['w'])+1);y0_,y1_=max(0,int(t['y'])),min(H,int(t['y']+t['h'])+1)
        if x1-x0<3 or y1_-y0_<3: continue
        cr=px.crop((x0,y0_,x1,y1_));cols=cr.getcolors(100000);bg=max(cols)[1]
        rows_=[y for y in range(cr.height) if any(sum(abs(a-b) for a,b in zip(cr.getpixel((x,y)),bg))>60 for x in range(cr.width))]
        # drop rows that are full-width rules
        rows_=[y for y in rows_ if not all(sum(abs(a-b) for a,b in zip(cr.getpixel((x,y)),bg))>20 for x in range(cr.width))]
        if rows_: boxes_.append((x0,x1,y0_+rows_[0],y0_+rows_[-1]+1,(t['fs'],t['fw'],t['col'])))
    pm=''
    side="25" if sheettop else "20"
    page=f"""<!doctype html><meta charset=utf-8>{fonts()}<style>
body{{margin:0;background:#fff;color:#1D1D1F;font:13px/1.5 Lora,'Gowun Dodum',sans-serif}}
#r{{width:1240px;padding:0;display:flex;gap:24px;align-items:flex-start;background:#fff}}
.l{{position:relative;width:449px;height:{H}px;flex:none}} .l img{{position:absolute;left:56px;width:393px;height:{H}px;border:0}}
.o{{position:absolute;left:56px;top:0;width:393px;height:{H}px}}
.m{{position:absolute;width:15px;height:15px;border-radius:8px;background:#1565C0;color:#fff;font:700 10px/15px Lora,sans-serif;text-align:center}}
.g{{position:absolute;left:44px;width:8px;border:solid #D32F2F;border-width:1px 0 1px 1px;box-sizing:border-box}}
.gl{{position:absolute;left:0;width:40px;text-align:right;color:#D32F2F;font:700 12px/16px Lora,sans-serif}}
.p{{position:absolute;width:5px;border:solid #E65100;border-width:1px 0;box-sizing:border-box;background:linear-gradient(#E65100,#E65100) 2px 0/1px 100% no-repeat}}
.pl{{position:absolute;color:#E65100;font:700 10px/12px Lora,sans-serif;background:rgba(255,255,255,.85);padding:0 1px;border-radius:2px}}
.t{{width:760px;flex:none;padding-top:10px}} h1{{font-size:18px;margin:0 0 4px}} p{{margin:0 0 8px;color:#6B6A6F;font-size:12px}}
table{{border-collapse:collapse;width:100%;margin-bottom:10px}} td,th{{border-bottom:1px solid #E6E4DF;padding:1px 5px;text-align:left;font-size:12px;line-height:1.5;vertical-align:top}}
th{{border-bottom:1px solid #1D1D1F}} .c{{text-align:center;white-space:nowrap}} .s{{max-width:210px}} i{{color:#6B6A6F;font-style:normal}} .bad{{color:#D32F2F;font-weight:700}}
</style><div id=r><div class=l><img src="{name}-s.png">{gm}<div class=o>{marks}</div>{pm}</div>
<div class=t><h1>{title} · 화면 값</h1><p>단위 px · 좌우 여백 {side} · 왼쪽 빨간 숫자 = 줄과 줄 사이 빈 높이 (글자는 기준 글자 높이로 잼) · 회색 × = 같은 글의 줄간격 배율 · 파란 번호 = 아래 표 · <span class=bad>빨강</span> = 규칙 밖 (줄간격 1.2·1.5·1.8·2.0 아님, 숫자가 Lora 아님)</p>
<table><tr><th>#<th>글자 (예)<th>글꼴<th class=c>크기<th class=c>굵기<th class=c>줄간격 (px)<th class=c>자간<th>색</tr>{rows}</table>
<table><tr><th>모양<th class=c>가로 × 세로<th class=c>모서리<th>테두리<th>바탕·색</tr>{brows}</table></div></div>"""
    open(f"/tmp/sB/_spec/{name}.html","w").write(page)
    c=B.new_context(viewport={'width':1240,'height':600},device_scale_factor=2);pg=c.new_page()
    pg.goto(f"http://localhost:8792/_spec/{name}.html");pg.evaluate("document.fonts.ready");pg.wait_for_timeout(900)
    h=int(pg.evaluate("document.getElementById('r').getBoundingClientRect().height"))+1
    pg.set_viewport_size({'width':1240,'height':max(H,h)});pg.screenshot(path=OUT+f"Spec-{name}.png");c.close()
    print(name,H,"->",max(H,h),len(mg),len(bx),len(ln))
def full(pg): pg.set_viewport_size({'width':393,'height':max(852,pg.evaluate("document.documentElement.scrollHeight"))});pg.wait_for_timeout(700)
def sheettop(pg):
    return pg.evaluate("""()=>{let e=document.elementFromPoint(196,innerHeight-5),r=null;while(e&&e!==document.body){const b=e.getBoundingClientRect();if(b.top>100&&b.width>=380)r=b.top;e=e.parentElement}return r}""")
ROOT={'journey':'#vq','myplan':'#plp','shelf':'#vp','cal':'#vc','votd':'#pop','plan':'#vl','planedit':'#vl','settings':'#vs','reset':'#rsp'}
def run(name,title,pg,sheet=False,xr=(16,377)):
    st=sheettop(pg) if sheet else None
    d=pg.evaluate(JS);d['cl']=pg.evaluate(CJS,ROOT.get(name));png=OUT+f"spec-src-{name}.png";pg.screenshot(path=png)
    build(name,title,d,png,st if st else None,(26,367) if sheet else xr)
with sync_playwright() as p:
    start(p)
    pg=new();run("journey","여정",pg)
    pg=new();pg.get_by_text("내 플랜",exact=True).first.click();pg.wait_for_timeout(900);run("myplan","여정 · 내 플랜 창",pg,True)
    pg=new();tab(pg,"책장");run("shelf","책장",pg)
    pg=new();tab(pg,"달력");run("cal","달력",pg)
    pg.locator("text=/^26$/").locator("visible=true").first.click();pg.wait_for_timeout(1200);run("votd","오늘의 말씀",pg,True)
    pg=new();tab(pg,"읽기 계획");run("plan","읽기 계획",pg)
    pg.locator("[data-edit]").locator("visible=true").first.click();pg.wait_for_timeout(900);full(pg);run("planedit","플랜 수정",pg,xr=(34,359))
    pg=new();tab(pg,"설정");full(pg);run("settings","설정",pg)
    pg=new();pg.evaluate("""document.querySelector('[data-t="r_rst"]').closest('button,[id],div').click()""");pg.wait_for_timeout(900);run("reset","초기화",pg,True)
    print("errors",errs)
