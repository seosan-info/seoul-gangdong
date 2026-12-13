# -*- coding: utf-8 -*-
"""강동구 사이트 로컬 검증(Playwright) — 384·390·1280px 넘침·콘솔오류·9탭·가이드 전 페이지."""
import json, os, re, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright

ROOT = '/workspace/work/seoul-gangdong'
PORT = int(os.environ.get('VPORT', '8823'))
OUT = ROOT + '/out'
os.makedirs(OUT, exist_ok=True)

GUIDE = ['guide/', 'guide/hospital/', 'guide/mart/', 'guide/sports/', 'guide/kids/', 'guide/trip/',
         'guide/event/', 'guide/deal/', 'guide/bus/', 'guide/dong/',
         'guide/dong/cheonho-dong/', 'guide/dong/seongnae-dong/', 'guide/dong/myeongil-dong/',
         'guide/dong/gil-dong/', 'guide/dong/amsa-dong/', 'guide/dong/dunchon-dong/',
         'guide/dong/godeok-dong/', 'guide/dong/sangil-dong/', 'guide/dong/gangil-dong/']


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    h = functools.partial(Q, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(('127.0.0.1', PORT), h)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


TABS = ['clinic', 'mart', 'fitness', 'park', 'kids', 'events', 'deal', 'bus', 'hotdeal']


def run():
    httpd = serve()
    rep = {'console': [], 'pageerror': [], 'tabs': {}, 'widths': {}, 'guide': {}, 'assets': {}}
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        for w in (384, 390, 1280):
            ctx = br.new_context(viewport={'width': w, 'height': 900}, device_scale_factor=1,
                                 user_agent='Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/131 Mobile Safari/537.36',
                                 geolocation=None, permissions=[])
            pg = ctx.new_page()
            pg.on('console', lambda m, w=w: rep['console'].append({'w': w, 'type': m.type, 'text': m.text[:300]})
                  if m.type == 'error' else None)
            pg.on('pageerror', lambda e, w=w: rep['pageerror'].append({'w': w, 'text': str(e)[:300]}))
            r = pg.goto(f'http://127.0.0.1:{PORT}/index.html?notrack=1', wait_until='load', timeout=90000)
            pg.wait_for_timeout(2500)
            rep['widths'][w] = {'status': r.status if r else None,
                                'sw': pg.evaluate('document.documentElement.scrollWidth'),
                                'cw': pg.evaluate('document.documentElement.clientWidth')}
            pg.screenshot(path=f'{OUT}/home-{w}.png', full_page=False)
            for t in TABS:
                try:
                    pg.click(f'button[data-tier="{t}"]', timeout=8000)
                    pg.wait_for_timeout(900)
                    info = pg.evaluate('''() => {
                      const l = document.getElementById('list');
                      return {cards: l ? l.querySelectorAll('.card').length : -1,
                              txt: l ? l.innerText.slice(0, 6000) : '',
                              sw: document.documentElement.scrollWidth};
                    }''')
                    bad = [x for x in ('undefined', 'NaN', 'null원') if x in info['txt']]
                    rep['tabs'][f'{w}:{t}'] = {'cards': info['cards'], 'bad': bad, 'sw': info['sw']}
                    if w in (384, 1280):
                        pg.screenshot(path=f'{OUT}/tab-{w}-{t}.png', full_page=False)
                except Exception as e:
                    rep['tabs'][f'{w}:{t}'] = {'error': str(e)[:200]}
            # 위치 버튼
            try:
                pg.click('#geobtn', timeout=6000)
                pg.wait_for_timeout(2200)
                rep[f'geo_{w}'] = pg.evaluate("document.querySelector('#geomsg')?.innerText.slice(0,300) || ''")
            except Exception as e:
                rep[f'geo_{w}'] = 'ERR ' + str(e)[:200]
            # 검색
            try:
                pg.fill('#q', '약국')
                pg.wait_for_timeout(900)
                rep[f'q_{w}'] = pg.evaluate("document.querySelectorAll('#list .card').length")
            except Exception as e:
                rep[f'q_{w}'] = 'ERR ' + str(e)[:150]
            body = pg.evaluate("document.body.innerText")
            rep[f'body_{w}'] = {'undefined': body.count('undefined'), 'NaN': body.count('NaN'),
                                'tel010': len(re.findall(r'010-', body)),
                                'leak': [x for x in ('성남', '강남구', '분당', '판교', '위례', '서초구', '과천', '서산') if x in body]}
            for path in GUIDE:
                r = pg.goto(f'http://127.0.0.1:{PORT}/{path}', wait_until='load', timeout=45000)
                pg.wait_for_timeout(250)
                rep['guide'][f'{w}:{path}'] = {
                    'status': r.status if r else None,
                    'h1': pg.evaluate("document.querySelector('h1')?.innerText.slice(0,80)||''"),
                    'sw': pg.evaluate('document.documentElement.scrollWidth'),
                    'cw': pg.evaluate('document.documentElement.clientWidth'),
                    'bad': [x for x in ('undefined', 'NaN') if x in pg.evaluate('document.body.innerText')],
                }
                if w == 384 and path in ('guide/', 'guide/dong/cheonho-dong/', 'guide/bus/', 'guide/trip/'):
                    pg.screenshot(path=f'{OUT}/g-384-{path.strip("/").replace("/", "-") or "root"}.png', full_page=False)
            for a in ('manifest.json', 'sw.js', 'sitemap.xml', 'robots.txt', 'icon-192.png', 'icon-512.png',
                      'icon-180.png', 'banner.jpg', 'og.jpg', 'data/../manifest.json'):
                if a.startswith('data/'):
                    continue
                r = pg.request.get(f'http://127.0.0.1:{PORT}/{a}')
                rep['assets'][f'{w}:{a}'] = r.status
            ctx.close()
        br.close()
    httpd.shutdown()
    json.dump(rep, open(OUT + '/verify.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in rep.items() if k in ('widths', 'console', 'pageerror')}, ensure_ascii=False)[:3000])
    print('tabs', json.dumps(rep['tabs'], ensure_ascii=False)[:3000])
    print('guide', json.dumps(rep['guide'], ensure_ascii=False)[:4000])
    print('assets', json.dumps(rep['assets'], ensure_ascii=False)[:1500])
    print('body', json.dumps({k: v for k, v in rep.items() if k.startswith('body_')}, ensure_ascii=False)[:1500])
    print('geo', rep.get('geo_384'), rep.get('geo_390'))


if __name__ == '__main__':
    run()
