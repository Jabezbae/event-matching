# event-matching — 큐 온 독립 웹 버전

`큐 온 — 전국 행사 입찰·인력·장비 올인원`을 앱 설치 없이 브라우저에서 바로 여는 정적 웹 버전입니다. (서버·DB·비용 0원, GitHub Pages)

- 라이브 URL: https://jabezbae.github.io/event-matching/
- OG 썸네일: `og-cover.png` (1200×630, `python3 make_og.py`로 재생성 — 배경 `downloads/event-staff-matching-bg.png` 사용)
- 정적 데이터: `data/listings.json` (+ `data/listings.js`, `window.CUEON_DATA` — 서버·파일 직접 열기에서도 동작)
  - 실제 나라장터 공공입찰 공고 43건 + 예시 20건 (구인 15 · 장비 2 · 푸드트럭 1 · 예시 입찰 2), 총 63건
  - 미니앱(`mini-apps/stage-crew-pro/`)의 `app.py` 시드 + `public_bids.py`에서 추출. 개인정보(지원자 연락처·계정 ID)는 포함하지 않음.
- 글 등록·지원·문의는 실시간 저장이 필요한 기능이라 웹에서는 저장하지 않고, 모달로 피클 앱(`https://pickle.com/s/qZe8Gr6KBOToiifbb2CBvg`)에 연결합니다. 공유 요약·링크 복사 지원.
- 딥링크: `?id=<번호>` (예: `/event-matching/?id=38` → 해당 공고 상세 시트 바로 열림)
- 피클 미니앱(`74bf58f8-b187-46f6-a67b-bc5f9de99693`)은 이 저장소와 별개이며 이 배포로 바뀌지 않습니다.
