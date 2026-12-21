# 강동구 생활정보 — `seoul-gangdong`

## 배포·정비 (2026-12-21)

- GitHub `seosan-info/seoul-gangdong` 공개 저장소 개통 · GitHub Pages(`main /`) 활성화 · `https://seosan-info.github.io/seoul-gangdong/`
- `index.html` 인라인 DATA 를 `data/*.json` 으로 외부화(2MB 이하 경량화), `tools/gen_guide.py` 가 `data/*.json` 을 읽도록 패치
- 지도: Leaflet/OSM 제거 → NAVER Maps API v3(`ncpKeyId=rsoqu5pd31`), `naverBusUrl` 모바일(`m.map.naver.com/bus/search`)·PC 분기
- 9번째 탭 `🎁 무료퀴즈`(free-quiz 링크)로 통일, 2026-12-21 기준 만료 할인·종료 축제 정리·신규 할인 반영


서울특별시 강동구(법정동 천호·성내·명일·길·암사·둔촌·고덕·상일·강일동) 생활정보를 한 장에 모은 정적 사이트입니다.
`seosan-info` 공통 구조(9개 탭 · 2026-12-12 슬림 UI · 쿠팡 `intent://` 미사용 원본 링크)를 따릅니다.

- 주소: `https://seosan-info.github.io/seoul-gangdong/`
- 상단 허브: `/seoul/?me=1` (서울 통합생활정보)
- 맨 위 띠배너: `https://seosan-info.github.io/hotdeal/` (`data-hotdeal-topbar="1"`)

> 2026-12-21 GitHub 저장소 개통 · `main /` Pages 활성화 · 경량화(`data/*.json`) · 네이버 지도 전환 완료.

## 탭과 수록량 (2026-12-13 기준)

| 탭 | 수량 | 출처 |
|---|---|---|
| 🏥 병의원·약국 | 1,276곳 (의원 482·치과 251·한의원 207·병원·요양병원 23·종합병원 3·보건기관 1·약국 309 / 🌙야간진료 260 · 🗓일·공휴일 128, 영업시간 768곳) | 건강보험심사평가원 공개자료 2026.9(병원·약국·세부정보·진료과목) + 카카오맵 진료시간 교차확인 |
| 🛒 마트·편의 | 702곳 (편의점 353 · 동네마트·식자재 158 · 생활·편의 151 · 대형마트·슈퍼 33 · 전통시장 7) | 카카오맵 공개 검색 2026-12-13 |
| 💪 운동·체육 | 698곳 (헬스·PT 223 · 요가·필라테스 159 · 태권도·무예 141 · 골프 117 · 공공체육·수영 58) | 카카오맵 |
| 🛝 놀이터·키즈 | 126곳 (근린공원·놀이터 96 · 키즈카페·실내놀이터 30) | 카카오맵 |
| 🚗 아이 나들이 | 680곳 (1시간 420 · 1~2시간 260, 실내 290) | 기존 지역 사이트 나들이 풀 + 강동구청 출발 OSRM 실제 도로 소요시간 ×1.03 |
| 🎉 축제·공연 | 8건 | 강동문화재단 공연·전시 상세 · 2026-12-21 만료 정리 |
| 🎁 내주변할인 | 48개 브랜드 · 507개 지점 | 12월 공용 할인 마스터(2026-12-13) + 카카오맵 강동구 지점 |
| 🚌 버스노선표 | 서울 시내버스·마을버스 30개 노선 + 강동구 지하철역 14곳 | 카카오맵 버스노선(2026-12-13 조회) · 서울교통공사 역 안내 |
| 🎁 무료퀴즈 | 실시간 연동 | `hotdeal/deals.json` · `free-quiz/` |

## 파일

- `index.html` — 빌드 산출물(`data/*.json` 외부화, 약 350KB). `index.template.html` + `build/` 스크립트로 생성(빌드 원본은 배포에서 제외)
- `guide/` — 탭별·동별 정적 SEO 페이지 19쪽(동 9곳 전부), `sitemap.xml`(19 URL)
- `banner.jpg` · `og.jpg` — 일자산 일출·암사동 선사유적·한강·강동아트센터를 그린 수채화풍 일러스트(생성 이미지)
- `sw.js` · `manifest.json` · 아이콘 — 안드로이드 홈 화면 추가용(PWA). `coupangIntent`/`coupangAppHandoff` 스니펫은 넣지 않았다
- `tools/gen_guide.py` — `index.html`의 `DATA`를 읽어 `guide/`와 `sitemap.xml`을 다시 만든다
- `build/` — 수집·빌드·검증 스크립트
  - `clinic_base.py`(심평원 CSV → 기본 데이터) · `clinic_kakao.py`(카카오맵 진료시간·전화) · `cat_harvest.py`(마트/운동/공원 수집) · `build_places.py` · `panel_extra.py`(매장 영업시간) · `kids_pool.py`+`kids_build.py`(OSRM 밴드) · `build_events.py` · `deals_harvest.py` · `bus_harvest.py` · `assemble.py` · `verify.py` · `probe.py` · `syntax_check.py`

## 빌드

```bash
python3 build/clinic_base.py                       # 심평원 CSV → raw/clinic_base.json
python3 build/clinic_kakao.py 900 5                # 카카오맵 진료시간(이어서 실행)
python3 build/cat_harvest.py mart|fit|park         # 카카오맵 상가 수집
python3 build/build_places.py                      # → raw/places_extra.json
python3 build/panel_extra.py                       # 매장 영업시간
python3 build/kids_pool.py && python3 build/kids_build.py   # 나들이 1h/2h(수도권 2시간 기준)
python3 build/build_events.py                      # 축제·공연·전시
python3 build/deals_harvest.py                     # 브랜드별 강동구 지점
python3 build/bus_harvest.py                       # 시내버스 노선
python3 build/assemble.py                          # 템플릿 + 데이터 → index.html
python3 tools/gen_guide.py                         # → guide/ · sitemap.xml
LD_LIBRARY_PATH=/workspace/work/libs/usr/lib/x86_64-linux-gnu:/workspace/work/libs2:/workspace/work/libs/lib/x86_64-linux-gnu \
  python3 build/verify.py && python3 build/probe.py && python3 build/syntax_check.py
```

## 원칙

- 개인 휴대전화(010-)·개인 이메일·API 키는 넣지 않는다(빌드 단계에서 제거, 검증에서 `010-` 0건 확인).
- 맛집·음식점 탭은 두지 않고, `📋 전체` 탭도 없다. 즐겨찾기는 상단 `☆` 버튼.
- 나들이 탭에는 `무료주차` 필터·태그·문구를 넣지 않는다. 요금·시간이 확인되지 않은 곳은 `요금 확인 필요`·`운영시간 확인 필요`로 남긴다.
- 축제·공연은 2026-12-13 ~ 2027-02-28에 끝나는 일정만 싣는다(2027-03-01 이후 종료 제외). 지난 일정은 뺀다.
- 서울 시내버스는 국토교통부 TAGO 미지원이라 정류장 실시간 도착 블록을 싣지 않고, 노선 카드(카카오맵 노선·정류장 보기)와 지하철역 표로 안내한다.
- 위치 정렬(`#geobtn`/`#geomsg`)은 12/12 슬림 UI에서 CSS로 숨기되 DOM에 남겨 카드의 `가까운순` 칩·차단 안내 팝업이 계속 동작한다.
- 상단 할인정보 링크는 쿠팡 파트너스 활동의 일환으로 수수료를 받을 수 있다.
