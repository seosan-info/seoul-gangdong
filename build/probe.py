# -*- coding: utf-8 -*-
"""세부 동작 점검 — 위치 버튼, 버스 지하철 카드, 축제 필터, 할인 링크, 핫딜."""
import json, os, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright

ROOT = '/workspace/work/seoul-gangdong'
PORT = 8824


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    h = functools.partial(Q, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(('127.0.0.1', PORT), h)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    httpd = serve()
    out = {}
    errs = []
    with sync_playwright() as p:
        br = p.chromium.launch(args=['--no-sandbox'])
        ctx = br.new_context(viewport={'width': 384, 'height': 900},
                             user_agent='Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/131 Mobile Safari/537.36')
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.goto(f'http://127.0.0.1:{PORT}/index.html?notrack=1', wait_until='load')
        pg.wait_for_timeout(2000)
        # 1) 위치 버튼(숨김 DOM) 핸들러 동작
        pg.evaluate("document.getElementById('geobtn').click()")
        pg.wait_for_timeout(3000)
        out['geo_msg'] = pg.evaluate("document.querySelector('#geomsg')?.innerText || ''")
        out['geo_pressed'] = pg.evaluate("document.getElementById('geobtn').getAttribute('aria-pressed')")
        out['locmodal_open'] = pg.evaluate("!document.getElementById('locmodal').hidden")
        pg.evaluate("document.querySelectorAll('[data-locclose]').forEach(b=>b.click())")
        pg.wait_for_timeout(400)
        out['locmodal_closed'] = pg.evaluate("document.getElementById('locmodal').hidden")
        # 2) 병의원 카드 지도 링크
        out['clinic_map_links'] = pg.evaluate("""() => {
          const a=[...document.querySelectorAll('#list .card a')].filter(x=>/지도|카카오|네이버/.test(x.textContent));
          return {n:a.length, nulls:a.filter(x=>!x.getAttribute('href')||x.getAttribute('href')==='null').length,
                  sample:a.slice(0,2).map(x=>x.getAttribute('href'))};
        }""")
        # 3) 버스 탭
        pg.click('button[data-tier="bus"]')
        pg.wait_for_timeout(1200)
        out['bus'] = pg.evaluate("""() => {
          const t=document.getElementById('list').innerText;
          return {has_subway:t.includes('지하철역'), subway:(t.match(/지하철역 (\\d+)곳/)||[])[1],
                  routes:(t.match(/강동 버스 (\\d+)개 노선/)||[])[1],
                  undefined:t.includes('undefined'), head:t.slice(0,300)};
        }""")
        # 4) 축제·공연 탭 필터 칩
        pg.click('button[data-tier="events"]')
        pg.wait_for_timeout(1000)
        out['events'] = pg.evaluate("""() => {
          const s=document.getElementById('subs').innerText;
          const l=document.getElementById('list').innerText;
          return {subs:s.slice(0,300), cards:document.querySelectorAll('#list .card').length,
                  fee_undefined:l.includes('undefined'), head:l.slice(0,260)};
        }""")
        # 5) 할인 탭
        pg.click('button[data-tier="deal"]')
        pg.wait_for_timeout(1000)
        out['deal'] = pg.evaluate("""() => {
          const c=document.querySelectorAll('#list .card').length;
          const a=[...document.querySelectorAll('#list a')].map(x=>x.getAttribute('href')||'');
          return {cards:c, nulls:a.filter(h=>!h||h==='null'||h==='undefined').length, sample:a.slice(0,4)};
        }""")
        # 6) 핫딜 탭
        pg.click('button[data-tier="hotdeal"]')
        pg.wait_for_timeout(2500)
        out['hotdeal'] = pg.evaluate("() => document.getElementById('list').innerText.slice(0,300)")
        # 7) 즐겨찾기 별 버튼 존재
        out['favstar'] = pg.evaluate("!!document.getElementById('favstar')")
        # 8) 나들이 탭 밴드
        pg.click('button[data-tier="kids"]')
        pg.wait_for_timeout(1000)
        out['kids'] = pg.evaluate("""() => {
          const s=document.getElementById('subs').innerText.replace(/\\n/g,'|');
          const t=document.getElementById('list').innerText;
          return {subs:s.slice(0,200), cards:document.querySelectorAll('#list .card').length,
                  undef:t.includes('undefined'), fee_check:(t.match(/요금 확인 필요/g)||[]).length};
        }""")
        ctx.close()
        br.close()
    httpd.shutdown()
    out['pageerrors'] = errs
    json.dump(out, open(ROOT + '/out/probe.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1)[:6000])


if __name__ == '__main__':
    main()
