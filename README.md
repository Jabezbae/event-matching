# event-matching — 큐 온 독립 웹 버전

`큐 온 — 전국 행사 입찰·인력·장비 올인원`을 앱 설치 없이 브라우저에서 바로 여는 정적 웹 버전입니다. (서버·DB·비용 0원, GitHub Pages)

- 라이브 URL: https://jabezbae.github.io/event-matching/
- OG 썸네일: `og-cover.png` (1200×630, `python3 make_og.py`로 재생성 — 배경 `downloads/event-staff-matching-bg.png` 사용)
- 정적 데이터: `data/listings.json` (+ `data/listings.js`, `window.CUEON_DATA` — 서버·파일 직접 열기에서도 동작)
  - 실제 나라장터 공공입찰 공고 43건 + 예시 26건 (구인 21 · 장비 2 · 푸드트럭 1 · 예시 입찰 2), 총 69건
  - 미니앱(`mini-apps/stage-crew-pro/`)의 `app.py` 시드 + `public_bids.py`에서 추출. 개인정보(지원자 연락처·계정 ID)는 포함하지 않음.
  - 역할 체계(2026-12-28 개편): 턴키(일괄)·총감독·무대감독(SM)·조감독(AD)·음향감독·오퍼레이터·조명감독·오퍼레이터·LED·영상감독·오퍼레이터·중계감독·TD/PD·설치·철거 크루·운행·장비 기사·진행·MC·공연·악기·백라인·경호·안전·주차·기타. 기존 역할값(오퍼·크루·알바·턴키 수주·발주 등)은 자동 정규화.
- 글 등록·지원·문의는 실시간 저장이 필요한 기능이라 웹에서는 저장하지 않고, 모달로 피클 앱(`https://pickle.com/s/qZe8Gr6KBOToiifbb2CBvg`)에 연결합니다. 상세 화면의 `이 글 링크 복사` 버튼으로 개별 글 딥링크만 복사합니다.
- 딥링크: `?k=<키>`(예: `/event-matching/?k=s:stage-manager-conference`, `/event-matching/?k=b:R26BK01911942`) 또는 구형 `?id=<번호>` → 해당 글 상세 시트 바로 열림
- 피클 미니앱(`74bf58f8-b187-46f6-a67b-bc5f9de99693`)은 이 저장소와 별개이며 이 배포로 바뀌지 않습니다.
