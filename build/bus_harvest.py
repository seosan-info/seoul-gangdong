# -*- coding: utf-8 -*-
"""강동구를 지나는 서울 시내버스 노선 — 카카오맵 버스 검색."""
import json, os, subprocess, sys, time, urllib.parse

ROOT = '/workspace/work/seoul-gangdong'
RAW = ROOT + '/raw'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/131.0.0.0 Safari/537.36')
Q = ['천호역', '강동역', '길동역', '굽은다리역', '명일역', '고덕역', '상일동역', '강일역',
     '암사역', '암사역사공원역', '강동구청역', '둔촌동역', '둔촌오륜역', '중앙보훈병원역',
     '강동구청', '강동구', '천호동', '성내동', '명일동', '고덕동', '암사동', '둔촌동',
     '길동', '상일동', '강일동']
TYPE = {'0101': '간선', '0102': '지선', '0103': '광역', '0105': '순환', '0109': '마을', '0110': '경기'}


def srch(q, pg=1):
    u = 'https://search.map.kakao.com/mapsearch/map.daum?q=' + urllib.parse.quote(q + ' 버스') + f'&msFlag=A&sort=0&page={pg}'
    for _ in range(3):
        s = subprocess.run(['curl', '-s', '-m', '25', '-H', f'User-Agent: {UA}',
                            '-H', 'Referer: https://map.kakao.com/', u], capture_output=True, text=True).stdout
        try:
            return json.loads(s)
        except Exception:
            time.sleep(1)
    return {}


def main():
    path = RAW + '/bus_routes_raw.json'
    data = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {'routes': {}, 'done': []}
    routes, done = data['routes'], set(data['done'])
    t0 = time.time()
    for q in Q:
        for pg in range(1, 5):
            key = f'{q}|{pg}'
            if key in done:
                continue
            if time.time() - t0 > 250:
                print('budget', flush=True)
                json.dump({'routes': routes, 'done': sorted(done)}, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
                return
            d = srch(q, pg)
            bus = d.get('bus') or []
            for b in bus:
                name = str(b.get('BUS_NAME') or '').strip()
                typ = str(b.get('BUS_TYPE_ID') or '')
                if not name or typ not in TYPE:
                    continue
                if str(b.get('RGN_D1_NAME') or '') not in ('서울', '경기', '인천'):
                    continue
                k = name + '|' + str(b.get('START_POINT')) + '|' + str(b.get('END_POINT'))
                if k in routes:
                    routes[k]['hits'] = routes[k].get('hits', 0) + 1
                    continue
                routes[k] = {
                    'no': name, 'type': TYPE[typ], 'start': b.get('START_POINT'), 'end': b.get('END_POINT'),
                    'first': b.get('BUS_FIRST_TIME') or '', 'last': b.get('BUS_LAST_TIME') or '',
                    'interval': b.get('BUS_INTERVAL_TIME') or '', 'rgn': b.get('RGN_D1_NAME'),
                    'rgn2': b.get('RGN_D2_NAME'), 'hits': 1,
                }
            done.add(key)
            if len(bus) < 15:
                break
        json.dump({'routes': routes, 'done': sorted(done)}, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
        print(q, len(bus), 'routes', len(routes), flush=True)
    json.dump({'routes': routes, 'done': sorted(done)}, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    print('DONE routes', len(routes))


if __name__ == '__main__':
    main()
