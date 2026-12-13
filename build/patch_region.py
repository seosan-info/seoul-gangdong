# -*- coding: utf-8 -*-
"""성남/강남 템플릿 → 강동구(seoul-gangdong) 지역 문구·버스·지하철 패치."""
import re, shutil

P = '/workspace/work/seoul-gangdong/index.template.html'
shutil.copy(P, P + '.bak')
s = open(P, encoding='utf-8').read()
orig = s
MISS = []


def rep(a, b, cnt=1):
    global s
    if a not in s:
        MISS.append(a[:70])
        return
    s = s.replace(a, b, cnt)


def sub(pat, b, flags=0):
    global s
    s2, n = re.subn(pat, b, s, count=1, flags=flags)
    if n == 0:
        MISS.append('RE:' + pat[:60])
    s = s2


# ── head ──
sub(r'<title>.*?</title>',
    '<title>강동구 생활정보 | 병의원·약국·마트·놀이터 __NP__곳 · 축제·공연 __NE__건</title>')
sub(r'<meta name="description" content=".*?">',
    '<meta name="description" content="서울 강동구 생활 정보를 한 장에. 병의원·약국 __NC__, 마트·편의 __NM__, 운동·체육 __NF__, '
    '놀이터·키즈카페 __NK__곳, 강동구청에서 차로 3시간 안 아이 나들이 __NJ__곳(__J1__·__J2__·__J3__), 축제·공연·전시 __NE__건, '
    '12월 할인·이벤트 __ND__개 브랜드(__NS__개 지점), 강동구를 지나는 시내버스·지하철 14개 역까지 2026년 12월 13일 기준 공개 자료와 지도 교차확인으로 정리했습니다.">')
sub(r'<meta name="keywords" content=".*?">',
    '<meta name="keywords" content="강동구, 강동, 천호동, 성내동, 명일동, 고덕동, 암사동, 둔촌동, 길동, 상일동, 강일동, '
    '강동아트센터, 일자산, 광나루한강공원, 암사동유적, 강동 병원, 야간병원, 소아과, 아이랑 갈만한곳, 마트 휴무일, 축제, 시내버스 시간표, 지하철">')
s = s.replace('https://seosan-info.github.io/seoul-gangnam/', 'https://seosan-info.github.io/seoul-gangdong/')
sub(r'<meta property="og:title" content=".*?">',
    '<meta property="og:title" content="강동구 — 지하철·야간병원·아이랑 갈만한곳·축제·할인 한눈에">')
sub(r'<meta property="og:description" content=".*?">',
    '<meta property="og:description" content="강동구를 지나는 시내버스·5·8·9호선 지하철 안내, 야간·휴일 병원·약국·소아과, '
    '일자산·광나루한강공원·강동아트센터 등 아이랑 갈 만한 곳, 축제·공연·전시, 마트 할인까지 한 페이지에.">')
sub(r'<meta property="og:site_name" content=".*?">', '<meta property="og:site_name" content="강동구 생활정보">')
sub(r'<meta property="og:image:alt" content=".*?">',
    '<meta property="og:image:alt" content="일자산과 한강이 만나는 강동의 풍경을 그린 수채화풍 일러스트 — 강동구 생활정보">')
sub(r'<meta name="twitter:title" content=".*?">',
    '<meta name="twitter:title" content="강동구 — 지하철·야간병원·아이랑 갈만한곳·축제·할인 한눈에">')
sub(r'<meta name="twitter:description" content=".*?">',
    '<meta name="twitter:description" content="강동구를 지나는 시내버스·5·8·9호선 지하철 안내, 야간·휴일 병원·약국·소아과, '
    '일자산·광나루한강공원·강동아트센터 등 아이랑 갈 만한 곳, 축제·공연·전시, 마트 할인까지 한 페이지에.">')

# ── 본문 ──
sub(r'<img src="\./banner\.jpg" alt="[^"]*"',
    '<img src="./banner.jpg" alt="일자산과 한강이 만나는 강동의 풍경을 그린 수채화풍 일러스트"')
rep('<span class="mark">강남 생활정보</span>', '<span class="mark">강동 생활정보</span>')
rep('강남구 생활정보 · 최종 업데이트', '강동구 생활정보 · 최종 업데이트')
rep('seosan-info.github.io/seongnam', 'seosan-info.github.io/seoul-gangdong')
rep('entry.1841348271=%EC%84%B1%EB%82%A8%EC%8B%9C', 'entry.1841348271=%EA%B0%95%EB%8F%99%EA%B5%AC')
rep('데이터 출처: 건강보험심사평가원 · 국토교통부(TAGO)',
    '데이터 출처: 건강보험심사평가원 · 카카오맵 · 서울교통공사')

# 자치구 선택 줄(성남 수정구/중원구/분당구 잔재) 제거
sub(r'\s*<div class="townrow" id="townrow" role="group" aria-label="자치구 선택">.*?</div>', '')

# ── 통계·즐겨찾기 키 ──
rep("site_stats/seongnam.json", "site_stats/seoul-gangdong.json")
rep("'seongnam_favs'", "'seoulgangdong_favs'")
rep("'seongnam_nearstop'", "'seoulgangdong_nearstop'")
rep("'seongnam_stop_sel'", "'seoulgangdong_stop_sel'")
rep("'seongnam_stops_v1'", "'seoulgangdong_stops_v1'")
rep("'seongnam_rs_'", "'seoulgangdong_rs_'")

# ── 버스 기준점·거점 ──
sub(r"const NS_DEF = \{[^}]*\};[^\n]*",
    "const NS_DEF = { lat: 37.53019332, lng: 127.1237925 };   /* 강동구청 — 위치를 못 받을 때 */")
rep("const NS_DEF_LABEL = '강남구청';", "const NS_DEF_LABEL = '강동구청';")
sub(r"const NS_HUBS = \[.*?\];", """const NS_HUBS = [
  { t:'천호역', ns:['천호역','천호역.현대백화점'] },
  { t:'강동역', ns:['강동역','강동역.강동성심병원'] },
  { t:'길동역', ns:['길동역'] },
  { t:'굽은다리역', ns:['굽은다리역'] },
  { t:'명일역', ns:['명일역'] },
  { t:'고덕역', ns:['고덕역'] },
  { t:'상일동역', ns:['상일동역'] },
  { t:'암사역', ns:['암사역'] },
  { t:'강동구청역', ns:['강동구청역','강동구청'] },
  { t:'둔촌동역', ns:['둔촌동역'] },
  { t:'중앙보훈병원역', ns:['중앙보훈병원역','중앙보훈병원'] },
  { t:'강동아트센터', ns:['강동아트센터','강동아트센터앞'] }
];""", re.S)

# ── 터미널 ──
sub(r'const TERM_INFO = \{[^\n]*\};',
    'const TERM_INFO = {"name": "동서울터미널·공항버스 (인접)", "addr": "서울 광진구 강변역로 50 · 강동구청에서 차로 약 20분", "tel": "", "date": "2026. 12. 13."};')
sub(r'const TERM_ROUTES = \[\];',
    'const TERM_ROUTES = [];   /* 강동구 안에 시외·고속터미널이 없어 인접 동서울터미널·공항버스는 카카오맵으로 연결 */')

# ── 안내 문구 ──
sub(r'const B_NOTE_CITY = "[^"]*";',
    'const B_NOTE_CITY = "카카오맵 버스노선 정보(2026-12-13 조회)에 등록된 서울 시내버스·마을버스 가운데 강동구를 지나는 노선입니다. '
    '노선별 첫차·막차는 기점 출발 시각이고, 정류장별 도착 시각과 실시간 위치는 카카오맵·서울시 버스정보(bus.seoul.go.kr)에서 확인할 수 있습니다. '
    '서울 시내버스는 국토교통부 TAGO에 등록되지 않아 TAGO 실시간 도착정보는 제공되지 않습니다. 시외·고속버스는 인접한 동서울터미널(광진구 강변역)을 이용합니다.";')
sub(r'const B_SRC_CITY = "[^"]*";',
    'const B_SRC_CITY = "카카오맵 버스노선(서울시 버스운행정보 기반, 2026-12-13 조회) · 서울시 버스정보 · 서울교통공사 지하철 안내";')

# ── 카카오 버스맵: 강동 기준(좌표 지정 없이 검색) ──
sub(r"const kakaoBusUrl = no => '[^']*' \+ encodeURIComponent\([^)]*\);",
    "const kakaoBusUrl = no => 'https://map.kakao.com/?q=' + encodeURIComponent('서울 ' + no + '번버스');")

# ── 지하철 카드 ──
sub(r'const SUBWAY = \[.*?\];', """const SUBWAY = [
  { s:'천호역', lines:['5호선','8호선'], ex:'5호선 ↔ 8호선 환승' },
  { s:'강동역', lines:['5호선'], ex:'천호대로·강동성심병원 방면' },
  { s:'길동역', lines:['5호선'], ex:'길동사거리 방면' },
  { s:'굽은다리역', lines:['5호선'], ex:'명일동 주거지 방면' },
  { s:'명일역', lines:['5호선'], ex:'명일동 중심·명일근린공원 방면' },
  { s:'고덕역', lines:['5호선'], ex:'고덕강일 공공주택지구 방면' },
  { s:'상일동역', lines:['5호선'], ex:'상일동·강동아트센터 방면' },
  { s:'강일역', lines:['5호선'], ex:'강일동·하남 미사 방면' },
  { s:'암사역', lines:['8호선'], ex:'암사동·암사동유적 방면' },
  { s:'암사역사공원역', lines:['8호선'], ex:'8호선 별내선 · 암사역사공원 방면' },
  { s:'강동구청역', lines:['8호선'], ex:'강동구청·천호공원 인접' },
  { s:'둔촌동역', lines:['5호선'], ex:'둔촌동 방면' },
  { s:'둔촌오륜역', lines:['9호선'], ex:'둔촌오륜길·일자산 방면' },
  { s:'중앙보훈병원역', lines:['9호선'], ex:'중앙보훈병원·일자산입구 방면' }
];""", re.S)
rep('🚇 강남구 지하철역 ${SUBWAY.length}곳', '🚇 강동구 지하철역 ${SUBWAY.length}곳')

# ── 화면 라벨 ──
rep("el.count.innerHTML = `<span class=\"where\">강남 버스</span>", "el.count.innerHTML = `<span class=\"where\">강동 버스</span>")
rep('강남 버스 ${rows.length}개 노선<span class="gn">', '강동 버스 ${rows.length}개 노선<span class="gn">')
rep('const DEAL_AREA = \'강남\';', "const DEAL_AREA = '강동';")
rep("'1h':'강남구청에서 차로 1시간 이내', '2h':'강남구청에서 차로 1시간 ~ 2시간', '3h':'강남구청에서 차로 2시간 ~ 3시간'",
    "'1h':'강동구청에서 차로 1시간 이내', '2h':'강동구청에서 차로 1시간 ~ 2시간', '3h':'강동구청에서 차로 2시간 ~ 3시간'")
rep('<span class="chip">${b.catLabel} · 강남 ${b.stores.length}곳</span>', '<span class="chip">${b.catLabel} · 강동 ${b.stores.length}곳</span>')
rep('<div class="brhead"><b>강남 ${b.stores.length}곳</b>', '<div class="brhead"><b>강동 ${b.stores.length}곳</b>')
rep('/* 카카오맵 버스: 강남 시내버스 실시간 위치', '/* 카카오맵 버스: 강동 시내버스 실시간 위치')
rep('/* ── 강남터미널 출발 노선', '/* ── 인접 터미널 출발 노선')
rep('/* ── 강남공용버스터미널 출발 시외·고속·공항', '/* ── 인접 터미널(동서울터미널) 출발 시외·고속·공항')
rep('· 출발 시각은 강남공용버스터미널 공식 배차시간표와', '· 출발 시각은 동서울터미널 공식 배차시간표와')
rep('f(\'🚌\', \'강남터미널 시외·고속·공항\'', "f('🚌', '인접 터미널 시외·고속·공항'")
rep('/* ── 강남 추가 ─', '/* ── 강동 추가 ─')
rep('const BM_CITY = "31020";   /* 국토부 TAGO · 강남구 */', 'const BM_CITY = "1000";   /* 국토부 TAGO · 서울 */')
rep("encodeURIComponent(no + '번버스 강남')", "encodeURIComponent(no + '번버스 강동')")
rep("encodeURIComponent(num + '번버스 강남')", "encodeURIComponent(num + '번버스 강동')")
rep('\'강남구 정류장 전체(약 1,700곳)', '\'강동구 정류장 전체(약 1,700곳)')

# 남은 강남 → 강동
s = s.replace('강남구', '강동구').replace('강남', '강동')

open(P, 'w', encoding='utf-8').write(s)
print('patched', len(orig), '→', len(s))
print('MISS', len(MISS))
for m in MISS[:20]:
    print('  ', m)
for w in ('성남', '강남', '분당', '판교', '위례', '남한산성', '서초', '과천', '서산'):
    n = s.count(w)
    if n:
        print('남은', w, n)
