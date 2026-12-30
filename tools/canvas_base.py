import json,os,shutil,re
from PIL import Image
T='/tmp/claude-tool-results/ddd57864-236d-54bc-8b3b-2328fe490165/'
c=json.load(open(T+'mcp-claude-artifacts-blob-1798536475134-mpqbb6-9e1c6a25.json'))
R='/home/claude/cv/pub7';shutil.rmtree(R,ignore_errors=True);os.makedirs(R+'/project/assets');O='/home/claude/cv/v136/out/'
SAME={'journey','shelf','cal','plan','settings','myplan'}
N=[('journey','여정'),('nomain','여정 · 대표 플랜 없음'),('myplan','여정 · 내 플랜 창'),('shelf','책장'),('cal','달력'),('votd','오늘의 말씀'),('plan','읽기 계획'),('planedit','플랜 수정'),('settings','설정'),('reset','초기화 창'),
('contact','문의하기 창'),('delplan','플랜 삭제 창'),('recalc','다시 계산 창'),('cvshow','책장 장·절 표시 창'),('range','읽을 범위 창'),('newplan','새 플랜 안내 창'),('backup','백업 알림 창'),('date','날짜 고르기 창')]
def art(path,title,png,w,h,line):
    q=Image.open(O+png[0]).convert('RGB').quantize(256,method=Image.Quantize.MEDIANCUT,dither=0);q.save(f'{R}/project/assets/{png[1]}',optimize=True)
    fr='<div style="position:absolute;inset:0;outline:4px solid #8C2333;outline-offset:-4px;pointer-events:none"></div>' if line else ''
    open(f'{R}/project/{path}','w').write(f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{title}</title><script src="./support.js"></script></head><body><x-dc><helmet><style>body{{margin:0}}</style></helmet>
<div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;background:#F7F6F3"><img src="./assets/{png[1]}" alt="{title}" style="display:block;width:{w}px;height:{h}px">{fr}</div>
</x-dc><script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}</script></body></html>''')
B=c['boards'];y=16063;NT=c['notes']
for n,t in N:
    v='ver 0.136' if n in SAME else 'ver 0.136 위 시안 (앱 반영 전)'
    a=Image.open(O+f'spec-src-{n}.png');h=a.height//3;s=Image.open(O+f'Spec-{n}.png');sh=s.height//2
    cp,vp=f'C-{n}.dc.html',f'V-{n}.dc.html';new=cp not in B
    art(cp,f'{t} · {v}',(f'spec-src-{n}.png',f'C-{n}-0136.png'),393,h,True);art(vp,f'{t} · 화면 값 · {v}',(f'Spec-{n}.png',f'Spec-{n}-0136.png'),1240,sh,False)
    if new:
        if n=='nomain': pos=(8986,6900),(9459,6900)
        else:
            pos=(5400,y),(6346,y)
            NT['nPop-'+n]=dict(NT['nR2r-reset'],text='팝업 · '+t.replace(' 창',''),y=y);c['noteOrder'].append('nPop-'+n);y+=max(h,sh)+80
        for p,(x,yy) in zip((cp,vp),pos):B[p]={'x':x,'y':yy,'w':0,'h':0,'page':'page-1'};c['order'].append(p)
    B[cp].update(w=393,h=h,title=f'{t} · {v}');B[vp].update(w=1240,h=sh,title=f'{t} · 화면 값 · {v}')
B['TextStyles-Sage.dc.html']['y']=y;NT['nR2r-styles']['y']=y
B['TextStyles-Sage.dc.html']['title']='세이지 · 텍스트 스타일과 색 · 창·말씀은 ver 0.136 시안 반영'
NT['nConfirmed']['text']='최종 구역 · ver 0.136 (393×852)';NT['nSpec']['text']='화면별 값 · ver 0.136 화면에서 잰 것'
# 텍스트 스타일 보드: 바뀐 줄만
s=open(T+'mcp-claude-artifacts-blob-1798537723322-qc356s-c049febf.html').read()
def row(i,f):
    global s
    a=s.index(f'line-height:1.2">{i} · ');a=s.rindex('<div style="display:flex;align-items:center;gap:40px',0,a);b=s.find('<div style="display:flex;align-items:center;gap:40px',a+10)
    new=f(s[a:b]);assert new!=s[a:b],i;s=s[:a]+new+s[b:]
def sub(*P):
    def f(r):
        for x,y_ in P:
            assert x in r,(x,r);r=r.replace(x,y_)
        return r
    return f
row(4,sub(('font-size:20px;font-weight:700','font-size:15px;font-weight:400'),('고운돋움 20 Bold 700 · 1.5 · 먹색','고운돋움 15 Regular 400 · 1.5 · 먹색'),('초기화 창 질문','모든 창의 첫 줄 (플랜 창 양식) · 12.29 시안 20 Bold → 15')))
row(9,sub(('color:#1D1D1F;background','color:#47464B;background'),('letter-spacing:1px;color:#47464B','letter-spacing:0px;color:#47464B'),('자간 1 · 1.5 · 먹색','1.5 · 말씀 먹색 #47464B'),('오늘의 말씀 본문 (영어 본문은 자간 0)','오늘의 말씀 본문, 영어 본문은 Lora 18 (한·영 같은 색) · 12.29 시안 #1D1D1F·#3A3A3C → #47464B')))
def r23(r):
    a=r.index('<div style="width:340px;flex:none">');b=r.index('<div style="width:420px')
    B_=lambda t,bg,co,bd:f"""<span style="font-family:'Gowun Dodum',sans-serif;font-size:15px;font-weight:500;line-height:1.5;letter-spacing:0px;color:{co};background:{bg};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;width:100px;height:45px;border-radius:999px;border:1px solid {bd}">{t}</span>"""
    q='&nbsp; &nbsp;'
    r=r[:a]+'<div style="width:340px;flex:none;display:flex;flex-wrap:wrap;gap:15px">'+B_('취'+q+'소','transparent','#1D1D1F','#CFCBC3')+B_('삭'+q+'제','#8C2333','#FFFFFF','#8C2333')+B_('적'+q+'용','#2F5D50','#FFFFFF','#2F5D50')+'</div>'+r[b:]
    a=r.index('고운돋움 15 Medium 500');b=r.index('</div></div></div>',a)
    return r[:a]+'고운돋움 15 Medium 500 · 1.5 · 높이 45 · 버튼 사이 15</div><div style="margin-top:6px;font-size:12px;line-height:1.5;color:#6B6A6F">모든 창과 플랜 수정 맨 아래. 취소·되돌리기: 1px #CFCBC3 테두리 / 확인·저장·적용: 딥그린 / 삭제: 버건디. 두 글자는 벌려 써요. 버튼 위·아래 여백 30 · 12.29 시안'+r[b:]
row(23,r23)
def r26(r):
    k=r.index('RESET');a=r.rindex('<span',0,k);return r[:a]+r[a:k].replace('#8C2333','#1D1D1F')+r[k:].replace('(먹색, 초기화는 버건디)','(모두 먹색, 12.29 시안)')
row(26,r26)
k=s.index('<div style="width:180px"><div style="height:60px;background:#6B6A6F');e=s.index('<div style="width:180px">',k+10);w=s[k:e]
new=w.replace('#6B6A6F;border','#47464B;border').replace('>회색<','>말씀 먹색<').replace('>#6B6A6F<','>#47464B<').replace('작은 글씨, 라벨, 값','오늘의 말씀 본문 (12.29 시안)');assert new.count('#47464B')==2,new
s=s[:k]+new+s[k:]
assert s.count('"height":4300')==1;s=s.replace('"height":4300','"height":4780');B['TextStyles-Sage.dc.html']["h"]=4780
s=s.replace('"제안"은 아직 앱에 없음','"제안"은 아직 앱에 없음 · 4·9·23·26번은 12.29 시안',1)
open(R+'/project/TextStyles-Sage.dc.html','w').write(s)
json.dump(c,open(R+'/project/canvas.json','w'),ensure_ascii=False)
print(y,len(B),sum(os.path.getsize(os.path.join(d,f)) for d,_,F in os.walk(R) for f in F)/1e6)
