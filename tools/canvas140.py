import json,os,shutil,re
src=open('canvas.py').read()
R0='/home/claude/cv/pub10/project/'
c=json.load(open(R0+'canvas.json'));R='/home/claude/cv/pub11';shutil.rmtree(R,ignore_errors=True);os.makedirs(R+'/project/assets');O='/home/claude/cv/v136/out/'
from PIL import Image
exec(src[src.index('SAME='):src.index("B=c['boards']")])
B=c['boards'];NT=c['notes'];ch=[]
for n,t in N:
    v='ver 0.140'
    h=Image.open(O+f'spec-src-{n}.png').height//3;sh=Image.open(O+f'Spec-{n}.png').height//2
    cp,vp=f'C-{n}.dc.html',f'V-{n}.dc.html'
    art(cp,f'{t} · {v}',(f'spec-src-{n}.png',f'C-{n}-0140.png'),393,h,True);art(vp,f'{t} · 화면 값 · {v}',(f'Spec-{n}.png',f'Spec-{n}-0140.png'),1240,sh,False)
    if (B[cp]['h'],B[vp]['h'])!=(h,sh):ch.append((n,B[cp]['h'],h,B[vp]['h'],sh))
    B[cp].update(h=h,title=f'{t} · {v}');B[vp].update(h=sh,title=f'{t} · 화면 값 · {v}')
NT['nConfirmed']['text']='최종 구역 · ver 0.140 (393×852)';NT['nSpec']['text']='화면별 값 · ver 0.140 화면에서 잰 것'
s=open(R0+'TextStyles-Sage.dc.html').read()
exec(src[src.index('def row('):src.index('row(4,')])
KO="'Gowun Dodum',sans-serif";LO="'Lora','Gowun Dodum',sans-serif";INK,GR,DG,BU='#1D1D1F','#6B6A6F','#2F5D50','#8C2333'
def sp(t,f,z,w,lh,ls,co):return f'<span style="font-family:{f};font-size:{z}px;font-weight:{w};line-height:{lh};letter-spacing:{ls}px;color:{co};background:#ECEAE5;">{t}</span>'
def bt(t,sel,w):return f'<span style="font-family:{LO};font-size:15px;font-weight:500;line-height:1.5;color:{"#FFFFFF" if sel else INK};background:{DG if sel else "transparent"};display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;width:{w}px;height:35px;border-radius:8px;border:1px solid {DG if sel else "#CFCBC3"}">{t}</span>'
def new(i,name,sample,val,use):
    def f(r):
        a=r.index('<div style="width:340px;flex:none');h=re.sub(r'(line-height:1.2">)\d+ · [^<]*',lambda m:m[1]+f'{i} · {name}',r[:a],1);t=r[r.rindex('</div></div></div>')+18:]
        return h+f'<div style="width:340px;flex:none">{sample}</div><div style="width:420px;flex:none;padding:10px 15px;border-left:2px solid #E6E4DF;box-sizing:border-box"><div style="font-size:15px;font-weight:500;line-height:1.5">{val}</div><div style="margin-top:6px;font-size:12px;line-height:1.5;color:#6B6A6F">{use}</div></div></div>'+t
    row(i,f)
G=' &nbsp;&nbsp;'
new(2,'큰 제목',sp('진행률',KO,25,700,1.8,2,INK),'고운돋움 25 Bold 700 · 자간 2 · 1.8 · 먹색','책장 "진행률", 달력 "12월"')
new(3,'분량 제목',sp('창세기 1–3장',LO,25,700,1.5,1,INK),'Lora + 고운돋움 25 Bold 700 · 자간 1 · 1.5 · 먹색','여정 카드 분량 제목 (늘 한 줄)')
new(4,'창 제목',sp('모든 기록을 삭제할까요?',KO,18,600,1.5,0,INK),'고운돋움 18 SemiBold 600 · 1.5 · 먹색','모든 창의 첫 줄. 아래 회색 설명 (17번)까지 20')
new(6,'플랜 이름',sp('이&nbsp;&nbsp;&nbsp;름',KO,15,400,2,0,GR)+G+sp('내 플랜',KO,15,400,2,0,INK),'고운돋움 15 Regular 400 · 2.0 · 먹색','플랜 카드 첫 줄 (19번과 같은 모양). 오른쪽에 연동 고리 15')
new(7,'구약·신약',sp('구 약',KO,20,400,1.8,0,GR)+G+sp('0.7 %',LO,20,500,1.8,0,INK),'이름 고운돋움 20 Regular 400 · 회색 + Lora 20 Medium 500 · 먹색 · 1.8','책장 구약·신약 두 칸 (% 아래 장 수는 24번)')
new(8,'목록 날짜',sp('26',LO,15,500,1.5,0,INK)+G+sp('Sat',LO,15,400,1.5,0,GR),'Lora 15 Medium 500 · 1.5 + Lora 15 Regular 400 · 1.5 · 회색','여정 목록 날짜·요일 (다음 읽을 곳 날짜는 딥그린, 주일 요일은 버건디)')
new(10,'목록 제목',sp('읽을말씀',KO,15,700,1.5,2,INK)+G+sp('To Read',LO,15,400,1.5,0,GR),'고운돋움 15 Bold 700 · 자간 2 · 1.5 + Lora 15 · 1.5 · 회색','여정 읽을말씀·읽은말씀, 책장 구약성경·신약성경 (아래 2px 먹색 선)')
new(12,'영어 부제',sp('Genesis 1–3',LO,15,400,1.5,1,BU),'Lora 15 Regular 400 · 자간 1 · 1.5 · 버건디','여정 카드 분량 제목 위 (늘 한 줄)')
new(19,'플랜 요약',sp('기&nbsp;&nbsp;&nbsp;간',KO,15,400,2,0,GR)+G+sp('2026.12.25 ~ 2028.01.25',LO,15,400,2,0,INK),'이름표 고운돋움 15 · 2.0 · 회색 + 내용 Lora 15 · 2.0 · 먹색','읽기 계획 플랜 카드·여정 내 플랜 창. 값 위치 한국어 80 · 영어 110. 순서: 기간·범위·순서·빈도·분량')
new(20,'달력 날짜',sp('17',LO,15,400,1.5,0,INK)+G+sp('6',LO,15,400,1.5,0,BU)+G+f'<span style="display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;background:{DG};color:#FFFFFF;font-family:{LO};font-size:15px;font-weight:600">26</span>','Lora 15 Regular 400 · 1.5','달력 날짜 (주일 버건디, 오늘 600 흰 글씨 + 딥그린 원 38)')
new(21,'장 칸',sp('7장',LO,15,500,1.5,0,INK)+G+sp('24절',LO,12,400,1.5,0,GR),'15 Medium 500 + 12 Regular 400 · 회색 · 1.5','책장 장 칸, 장·절 표시 창 예시 칸. 안 읽은 칸 테두리 1px #CFCBC3, 읽은 칸 딥그린')
new(22,'옵션 버튼',bt('6개월',0,63)+' &nbsp;'+bt('12개월',1,63),'15 Medium 500 · 1.5 · 높이 35 · 모서리 8','플랜 수정 옵션. 안 고른 것 1px #CFCBC3 테두리 / 고른 것 딥그린 바탕. 날짜 창 기간 버튼은 높이 45 둥근 모양, 읽을 범위 창은 딥그린 테두리 + 순서 숫자 12 (딥그린)')
new(24,'작은 글씨',sp('6 / 929장',LO,12,400,1.5,0,GR),'12 Regular 400 · 1.5 · 회색 (숫자·영어는 Lora)','책장 구약·신약 장 수와 권 번호, 장 칸 절 수, 오늘의 말씀 날짜')
new(25,'안내 글 · 초록 옵션',sp('1일 앞서 가고 있어요.',KO,15,400,1.5,0,GR)+'<br>'+sp('&gt;&nbsp; 빈도·분량은 그대로 두고',KO,15,400,1.5,0,DG),'고운돋움 15 · 1.5 · 회색 / 누르는 글은 딥그린','응원 문구, 플랜 수정 안내 글, 달력 안내 글 / 플랜 수정의 조정 옵션')
new(26,'작은 대문자',sp('DAY',LO,15,400,1.5,1,GR)+G+sp('RESET',LO,12,400,1.5,2,INK),'DAY·달력 요일 Lora 15 · 1.5 · 회색 / 창 머리줄 Lora 12 · 자간 2 · 1.5 · 먹색','여정 DAY는 자간 1, 달력 요일은 자간 0 (주일 버건디)')
s=s.replace(' · 버튼 위·아래 여백 30 · 12.29 시안','').replace(' 버튼 위·아래 여백 30 · 12.29 시안',' 버튼 위·아래 여백 30').replace(' · 12.29 시안 #1D1D1F·#3A3A3C → #47464B','').replace('오늘의 말씀 본문 (12.29 시안)','오늘의 말씀 본문').replace(' · 12.30 굵기 300 → 500 (ver 0.138)','').replace(' · 굵기 400 (ver 0.139)','').replace(' · 12.30 고른 탭 굵기 600 → 400 (ver 0.138)','')
s=s.replace('500·700은 브라우저가 굵게 흉내 낸 모양이에요','500은 400과 똑같이 보이고, 600·700은 브라우저가 굵게 흉내 낸 모양이에요').replace('한 줄은 1.2, 여러 줄은 1.5가 기본, 플랜 요약은 2.0','12·15·18은 1.5, 20 이상은 1.8이 기본, 플랜 요약은 2.0, 여정 분량 제목은 1.5')
def rp(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rp('ver 0.116 기준 + 12.26 의견 반영 · "제안"은 아직 앱에 없음 · 4·9·23·26번은 12.29 시안','ver 0.140 앱에서 잰 값')
s=re.sub(r'<div style="padding:10px 0;border-bottom:1px solid #E6E4DF">"제안" 표시는.*?</div>','',s)
rp('줄 구분선, 막대 바탕, 칩 테두리','줄 구분선, 막대 바탕');rp('설정 묶음 제목 아래, 플랜 사이','고르지 않은 옵션·취소 버튼 테두리, 설정 묶음 제목 아래, 플랜 사이')
rp('이 보드는 ver 0.116 앱 화면에서 실제로 잰 값이에요','이 보드는 ver 0.140 앱 화면에서 실제로 잰 값이에요');rp('묶음 제목·플랜 이름·달 묶음·말씀 본문 1','묶음 제목·분량 제목·달 묶음 1')
B['TextStyles-Sage.dc.html']['title']='세이지 · 텍스트 스타일과 색 · ver 0.140'
print('남은 낡은 말',re.findall('.{0,40}(?:시안|제안|지금 앱).{0,40}',re.sub('<[^>]+>',' ',s))[:12]);print('E6E4DF 설명',re.findall('.{0,30}#(?:E6E4DF|CFCBC3)<.{0,200}',s)[:3])
open(R+'/project/TextStyles-Sage.dc.html','w').write(s)
json.dump(c,open(R+'/project/canvas.json','w'),ensure_ascii=False)
print('height changes',ch)

o=json.load(open(R0+'canvas.json'));X=c['boards']
K=[k for k in X if X[k].get('page')=='page-1']
for i,k in enumerate(K):
    for m in K[i+1:]:
        p,q=X[k],X[m]
        if p['w'] and q['w'] and p['x']<q['x']+q['w'] and q['x']<p['x']+p['w'] and p['y']<q['y']+q['h'] and q['y']<p['y']+p['h']:print('겹침',k,m)
