# -*- coding: utf-8 -*-
"""강동구 DATA 조립 — index.template.html → index.html"""
import json, re, sys
from urllib.parse import quote

ROOT = '/workspace/work/seoul-gangdong'
RAW = ROOT + '/raw'
TPL = ROOT + '/index.template.html'
OUT = ROOT + '/index.html'
SITE = 'https://seosan-info.github.io/seoul-gangnam/'


def load(p):
    return json.load(open(RAW + p, encoding='utf-8'))


KT_LABEL = {'theme': '테마파크·놀이공원', 'museum': '박물관·미술관', 'nature': '공원·자연·숲',
            'water': '물놀이·호수', 'camp': '캠핑·야영', 'history': '역사·전통 유적', 'etc': '나들이 명소'}


def main():
    base = load('/clinic_base.json')
    panel = load('/clinic_panel.json')
    extra = load('/places_extra.json')
    epanel = load('/extra_panel.json')
    kids = load('/kids_sel.json')
    events = load('/events.json')
    dmaster = load('/deals_master.json')
    bstores = load('/brand_stores.json')
    busraw = load('/bus_routes_raw.json')['routes']

    places = []
    for p in base:
        key = p['n'] + '|' + p['addr']
        pn = panel.get(key) or {}
        if pn:
            if pn.get('kakao_id'):
                p['kakao_id'] = pn['kakao_id']
                p['kakao'] = 'https://place.map.kakao.com/' + str(pn['kakao_id'])
            if not p.get('tel') and pn.get('kakao_tel'):
                p['tel'] = pn['kakao_tel']
            if not p.get('hours') and pn.get('hours'):
                p['hours'] = pn['hours']
                p['hx'] = pn.get('hx') or p.get('hx')
                p['night'] = bool(pn.get('night'))
                p['holiday'] = bool(pn.get('holiday'))
                p['hours_note'] = pn.get('hours_note') or p.get('hours_note')
                # 배지 다시 구성
                b = []
                if p['night']:
                    b.append({'k': 'night', 't': '야간진료', 's': ''})
                if p['holiday']:
                    b.append({'k': 'holiday', 't': '일·공휴일 진료', 's': ''})
                p['badges'] = b
                p['evidence'].append({'type': 'kakao', 'detail': '카카오맵 장소 영업·진료시간'})
        if not p.get('lat') or not p.get('lng'):
            continue
        p.pop('kind', None)
        places.append(p)

    for p in extra:
        pn = epanel.get(str(p.get('kakao_id'))) or {}
        if pn.get('hours'):
            p['hours'] = pn['hours']
            p['hx'] = pn.get('hx', '')
            p['hours_note'] = pn.get('hours_note')
            if pn.get('holiday'):
                p['badges'] = [{'k': 'holiday', 't': '일·공휴일 진료', 's': ''}]
        if not p.get('tel') and pn.get('tel'):
            p['tel'] = pn['tel']
        if p['g'] == 'mart_cvs':
            p['features'] = []
        if p['g'] == 'park_play':
            p['fee'] = p.get('fee') or '무료'
        if p['g'] == 'park_kids' and not p.get('fee'):
            p['fee'] = '이용료 매장 문의'
        p.pop('src_cat', None); p.pop('rev', None)
        places.append(p)

    K = []
    for k in kids:
        band = k['_band']
        fee = (k.get('fee') or '').strip()
        if fee in ('', '확인 안내', '확인 필요', '미정', '문의'):
            fee = '요금 확인 필요'
        fee = fee.replace('무료주차', '').strip() or '요금 확인 필요'
        hours = (k.get('hours') or '').strip()
        if hours in ('', '확인 안내', '확인 필요', '미정', '문의'):
            hours = '운영시간 확인 필요'
        age = (k.get('age') or '').strip()
        if not age:
            age = {'theme': '전체', 'museum': '초등 이상', 'nature': '전체', 'water': '전체',
                   'camp': '초등 이상', 'history': '전체', 'etc': '전체'}.get(k.get('kt'), '전체')
        desc = (k.get('desc') or '').strip()
        # 다른 지역 사이트에서 온 설명의 '○○시청에서 차로 …', '운영시간·요금은 … 확인하세요' 문장은 이 사이트 기준이 아니므로 걷어낸다
        desc = re.sub(r'\s*\(\s*\d+(?:\.\d+)?\s*km\s*\)', '', desc)
        desc = re.sub(r'[^.]*에서 차로[^.]*\.\s*', '', desc)
        desc = re.sub(r'[^.]*거리입니다\.\s*', '', desc)
        desc = re.sub(r'[^.]*(?:확인하세요|확인하십시오|공식 안내)[^.]*\.\s*', '', desc)
        desc = re.sub(r'\s+', ' ', desc).strip(' ,·.')
        desc = re.sub(r'(서울|경기|인천|강원|충북|충남|전북|전남|경북|경남)\s*[가-힣]{1,6}(시|군|구)에 있는 (명소·기타|박물관·전시|공원·자연·숲|캠핑·야영|체험·동물|물가·계곡·호수|역사와 전통을 둘러보는 유적·문화재) 명소\.\s*', '', desc)
        desc = re.sub(r'\s+', ' ', desc).strip(' ,·.')
        if len(desc) < 10:
            desc = ''
        if desc:
            desc = desc if desc.endswith('.') else desc + '.'
        else:
            desc = ''
        K.append({
            'n': k['n'], 'region': k.get('region') or '서울', 'min': int(k['_min']),
            'km': round(_km(k['lat'], k['lng']), 1), 'band': band,
            'age': age, 'fee': fee, 'hours': hours, 'desc': desc or f"{(k.get('region') or '서울')}의 {KT_LABEL.get(k.get('kt') or 'etc', '나들이 명소')}.",
            'tags': ' '.join([k['n'], k.get('region') or '서울', desc[:40], age, fee, '나들이', '아이', '키즈', '아이 나들이']),
            'kakao': k.get('kakao') or ('https://map.kakao.com/?q=' + quote(k['n'])),
            'naver': k.get('naver') or ('https://map.naver.com/p/search/' + quote(k['n'])),
            'cat': 'kids', 'kt': k.get('kt') or 'etc', 'g': band, 'lat': k['lat'], 'lng': k['lng'],
            'indoor': bool(k.get('indoor')), 'drive_from': '강동구청',
            'addr': k.get('addr') or '', 'src': '기존 지역 사이트 나들이 자료 교차확인(2026-12-13)',
            'origin': 'site',
            'note': f'거리·시간: 강동구청 기준 도로 경로(OSRM) ×1.03 보정값, 2026-12-13 계산. 실제 교통 상황에 따라 10분 안팎 차이가 날 수 있음.',
        })

    EV = []
    for e in events:
        m = [x for x in e['months'] if x >= '2026-12']
        r = {k: v for k, v in e.items() if k not in ('start', 'end')}
        r['months'] = m
        EV.append(r)

    # deals
    brands = []
    for b in dmaster['brands']:
        st = bstores.get(b['id']) or []
        if not st:
            continue
        ev = b.get('events') or []
        desc = f"강동구 {b['name']} {len(st)}곳. " + (f"{ev[0]['t']} 외 {len(ev)-1}건." if len(ev) > 1 else (ev[0]['t'] + '.' if ev else '진행 이벤트 확인 필요.'))
        brands.append({
            'id': b['id'], 'name': b['name'], 'cat': b['cat'], 'catLabel': b.get('catLabel'),
            'icon': b.get('icon'), 'desc': desc, 'events': ev, 'stores': st,
            'live': _live(ev),
        })
    deals = {'brands': brands, 'updated': '2026-12-13'}

    # bus
    rows = sorted(busraw.values(), key=lambda r: (r['type'] != '간선', r['type'], _natkey(r['no'])))
    city = []
    for r in rows:
        note = f"{r['type']}버스" + (f" · 배차 {r['interval']}" if r.get('interval') else '')
        city.append({'no': r['no'], 'dest': f"{r['start']} → {r['end']}", 'first': r['first'],
                     'last': r['last'], 'times': [], 'note': note,
                     'from': r['start'], 'to': r['end'], 'via': '', 'head': r.get('interval') or '',
                     'tp': r['type']})
    # 템플릿의 지하철역 목록을 읽어 DATA.bus.subway 로 옮긴다(가이드 /guide/bus/ 에도 쓴다)
    subway = []
    msub = re.search(r"const SUBWAY = \[(.*?)\n\];", open(TPL, encoding='utf-8').read(), re.S)
    if msub:
        for o in re.finditer(r"\{\s*s:'([^']+)'\s*,\s*lines:\[([^\]]*)\]\s*,\s*ex:'([^']*)'\s*\}", msub.group(1)):
            lines = [x.strip()[1:-1] for x in o.group(2).split(',') if x.strip()]
            subway.append({'s': o.group(1), 'lines': lines, 'ex': o.group(3)})

    bus = {'city': city,
           'subway': subway,
           'term_info': {'name': '동서울터미널 (인접)', 'addr': '서울 광진구 강변역로 50 · 강동구청에서 차로 약 20분',
                         'tel': '', 'date': '2026-12-13 기준'},
           'note': '강동구를 지나는 지하철은 5호선(천호·강동·길동·굽은다리·명일·고덕·상일동·강일), 8호선(암사·천호·강동구청·암사역사공원), '
                   '9호선(둔촌오륜·중앙보훈병원) 14개 역입니다. 서울 시내버스는 국토교통부 TAGO에 등록되지 않아 실시간 도착정보는 '
                   '카카오맵·서울시 버스정보(bus.seoul.go.kr)에서 확인합니다. 시외·고속버스는 인접한 동서울터미널(광진구 강변역)을 이용합니다.'}

    DATA = {
        'places': places, 'kids': K, 'parks': [], 'events': EV, 'deals': deals, 'bus': bus,
        'meta': {
            'n_all': len(places) + len(K) + len(EV),
            'n_place': len(places), 'n_kid': len(K), 'n_park': 0,
            'n_event': len(EV), 'n_deal': len(brands),
            'months': ['2026-12', '2027-01', '2027-02'],
            'updated': '2026-12-13', 'events_updated': '2026-12-13',
        },
    }
    js = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

    tpl = open(TPL, encoding='utf-8').read()
    n_place = len(places)
    n_clinic = sum(1 for p in places if p['g'] == 'clinic') + sum(1 for p in places if p['g'] == 'pharm')
    n_mart = sum(1 for p in places if p['g'].startswith('mart'))
    n_fit = sum(1 for p in places if p['g'].startswith('fit'))
    n_park = sum(1 for p in places if p['g'].startswith('park'))
    band = {b: sum(1 for k in K if k['band'] == b) for b in ('1h', '2h', '3h')}
    n_store = sum(len(b['stores']) for b in brands)
    rep = {
        '__NP__': f'{n_place:,}', '__NC__': f'{n_clinic:,}', '__NM__': f'{n_mart:,}',
        '__NF__': f'{n_fit:,}', '__NK__': f'{n_park:,}', '__NJ__': f'{len(K):,}',
        '__J1__': f'{band["1h"]:,}', '__J2__': f'{band["2h"]:,}', '__J3__': f'{band["3h"]:,}',
        '__NE__': f'{len(EV):,}', '__ND__': str(len(brands)), '__NS__': f'{n_store:,}',
        '__NB__': f'{len(city):,}',
    }
    html = tpl
    for k, v in rep.items():
        html = html.replace(k, v)
    assert '__DATA__' in html
    html = html.replace('const DATA = __DATA__;', 'const DATA = ' + js + ';')
    # BUS 주입
    html = re.sub(r'const BUS = \{.*?\};', 'const BUS = ' + json.dumps(bus, ensure_ascii=False, separators=(',', ':')) + ';', html, count=1, flags=re.S)
    html = html.replace('const TERM_ROUTES = [];', 'const TERM_ROUTES = [];', 1)
    open(OUT, 'w', encoding='utf-8').write(html)
    print('index.html', len(html), 'places', n_place, 'kids', len(K), 'events', len(EV), 'brands', len(brands), 'routes', len(city))


def _live(events):
    """이벤트 기간 문구(w)를 읽어 2026-12-13 기준 아직 끝나지 않은 이벤트가 있는지 본다."""
    import datetime
    today = datetime.date(2026, 12, 13)
    for e in events or []:
        w = str(e.get('w') or '')
        m = re.search(r'(20\d\d)\.(\d{1,2})\.(\d{1,2})\s*[~\-]\s*(?:(20\d\d)\.)?(\d{1,2})\.(\d{1,2})', w)
        if m:
            y2 = int(m.group(4) or m.group(1)); mo = int(m.group(5)); d = int(m.group(6))
            try:
                end = datetime.date(y2, mo, d)
            except ValueError:
                return True
            if end >= today:
                return True
            continue
        return True   # 기간을 숫자로 못 읽는 상시·매월 이벤트는 진행 중으로 본다
    return False


def _km(lat, lng):
    import math
    R = 6371; p = math.radians
    x = (lng - 127.1237925) * p(1) * math.cos(p((lat + 37.53019332) / 2)); y = (lat - 37.53019332) * p(1)
    return R * math.sqrt(x * x + y * y)


def _natkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]


if __name__ == '__main__':
    main()
