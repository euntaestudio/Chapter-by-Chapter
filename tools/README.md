# 디자인 1B팀 캔버스 도구 (앱에는 들어가지 않음)
- 화면별 값 판과 최종 화면을 찍는 스크립트예요. 앱 코드는 main이 기준이에요.
- 순서: 저장소 main의 index.html에서 env(safe-area-inset-top) → 59px, bottom → 34px로 바꿔 /tmp/sB에 두고 (fonts 등도 같이) 8792 포트로 띄움 → spec140.py → canvas140.py → 캔버스에 올림.
- 원래 자리: lib_a.py = /home/claude/cv/lib.py, lib_b.py = /home/claude/cv/v123b/lib.py, spec_base.py = /home/claude/cv/v123b/spec.py, 나머지 = /home/claude/cv/v136/. 결과는 v136/out.
- canvas140.py는 직전 캔버스의 canvas.json과 TextStyles-Sage.dc.html을 읽어 이미지·제목만 바꿔요. 다음에 쓸 때는 캔버스에서 두 파일을 새로 받고, 텍스트 스타일을 고치는 줄 (new·row·rp)은 필요한 것만 남겨요.
