# -*- coding: utf-8 -*-
"""강동구 축제·공연·전시 데이터(2026-12-13 기준, 강동구청 출발 2시간 이내).

출처: 강동문화재단(gdfac.or.kr) 공연/전시 월간·상품 상세(2026-12-13 조회),
      시정일보·문화일보·서울& 보도(2026-11~12).
종료일 2027-02-28 이전 일정만 싣고, 이미 끝난 일정은 뺀다.
"""
import json
from datetime import date

ROOT = '/workspace/work/seoul-gangdong'
OUT = ROOT + '/raw/events.json'
TODAY = date(2026, 12, 13)
LIMIT = date(2027, 2, 28)
G = 'https://www.gdfac.or.kr/product/ko/performance/'
VENUE = '강동아트센터'
ADDR = '서울 강동구 동남로 870'
LAT, LNG, DRIVE = 37.55129594, 127.15756248, 8

E = [
    # ── 전시 ──
    dict(name='커다란 예술, 신나는 놀이', kind='exhibition', tlabel='전시', exh=True,
         venue='강동아트센터 복합문화공간 아트랑', start='2026-12-02', end='2026-12-31',
         period='2026-12-02(수)~12-31(목)', time='화~일 10:00~18:00 (입장마감 17:00, 월요일 휴관)',
         age='전체 관람가', fee='어린이 12,000원 · 성인 8,000원 (36개월 미만 무료)',
         desc='아이들이 직접 만지고 움직이며 즐기는 놀이형 기획전. 아트랑 전관에서 60분가량 체험한다.',
         link=G + '258550', status='확정(강동문화재단)'),
    dict(name='손끝에 닿은 강동', kind='exhibition', tlabel='전시', exh=True,
         venue='강동아트센터 아트갤러리 그림', start='2026-12-03', end='2026-12-18',
         period='2026-12-03(목)~12-18(금)', time='10:00~18:00 (월요일 휴관)',
         age='전체 관람가', fee='무료',
         desc='강동의 풍경과 사람을 손끝의 감각으로 담은 기획 전시. 한국문화예술위원회 후원.',
         link=G + '258557', status='확정(강동문화재단)'),
    dict(name='2027 겨울방학 체험전 <브레드 이발소: 미래놀이터>', kind='exhibition', tlabel='전시', exh=True,
         venue='강동아트센터 복합문화공간 아트랑', start='2027-01-08', end='2027-02-28',
         period='2027-01-08(금)~02-28(일)', time='운영시간 확인 필요 (월요일 휴관)',
         age='전체 관람가', fee='요금 확인 필요 (강동문화재단 02-440-0500)',
         desc='인기 애니메이션 브레드 이발소 세계관에 로봇 대결·드론 체험을 더한 겨울방학 체험전. 아트랑 1~3층 전관.',
         link='https://www.gdfac.or.kr', status='확정(강동문화재단, 2026-12-11 보도)'),
    # ── 12월 공연 ──
    dict(name='마티네 콘서트Ⅴ : 윈터 마티네 — 송영훈의 4 첼리스트', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-16', end='2026-12-16',
         period='2026-12-16(수)', time='11:00 (약 70분)',
         age='8세 이상', fee='전석 30,000원',
         desc='첼리스트 송영훈과 4인의 첼로 앙상블이 들려주는 탱고와 크리스마스 선율.',
         link=G + '258460', status='확정(강동문화재단)'),
    dict(name='2026 한영 아모레 콘체르토', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-17', end='2026-12-17',
         period='2026-12-17(목)', time='18:00 (180분, 인터미션 15분)',
         age='36개월 이상', fee='전석 무료',
         desc='한영고등학교가 여는 관현악·합창 정기 연주회. 대관 공연으로 전석 무료.',
         link=G + '258559', status='확정(강동문화재단)'),
    dict(name='뮤지컬 집들이 콘서트 in GAC 〈어쩌다 요지경〉', kind='performance', tlabel='공연',
         venue='강동아트센터 소극장 드림', start='2026-12-18', end='2026-12-18',
         period='2026-12-18(금)', time='20:00 (약 100분)',
         age='8세 이상', fee='전석 60,000원',
         desc='뮤지컬 배우들이 객석 가까이에서 들려주는 갈라 콘서트 3일 중 첫 무대.',
         link=G + '258535', status='확정(강동문화재단)'),
    dict(name='이자람 판소리 갈라 시리즈 <바탕>', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-19', end='2026-12-19',
         period='2026-12-19(토)', time='17:00 (약 70분)',
         age='8세 이상', fee='R석 60,000원 · S석 50,000원 · A석 40,000원',
         desc='소리꾼 이자람이 고수 이준형과 함께 <심청가>·<수궁가> 주요 대목을 들려주는 판소리 갈라.',
         link=G + '258496', status='확정(강동문화재단)'),
    dict(name='뮤지컬 집들이 콘서트 in GAC 〈혜성특급〉', kind='performance', tlabel='공연',
         venue='강동아트센터 소극장 드림', start='2026-12-19', end='2026-12-19',
         period='2026-12-19(토)', time='17:00 (약 100분)',
         age='8세 이상', fee='전석 60,000원',
         desc='집들이 콘서트 둘째 날. 뮤지컬 넘버를 중심으로 꾸민 갈라 무대.',
         link=G + '258536', status='확정(강동문화재단)'),
    dict(name='2026 필하모닉스 내한공연', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-20', end='2026-12-20',
         period='2026-12-20(일)', time='17:00 (약 110분)',
         age='8세 이상', fee='R석 80,000원 · S석 50,000원 · A석 30,000원',
         desc='빈 필하모닉·베를린 필하모닉 연주자들이 클래식과 재즈, 팝을 넘나드는 무대.',
         link=G + '258527', status='확정(강동문화재단)'),
    dict(name='뮤지컬 집들이 콘서트 in GAC 〈삼타클로스〉', kind='performance', tlabel='공연',
         venue='강동아트센터 소극장 드림', start='2026-12-20', end='2026-12-20',
         period='2026-12-20(일)', time='17:00 (약 100분)',
         age='8세 이상', fee='전석 60,000원',
         desc='집들이 콘서트 마지막 날 크리스마스 특집 무대.',
         link=G + '258537', status='확정(강동문화재단)'),
    dict(name='[베스티클럽] 이자람, 판소리를 이야기하다', kind='performance', tlabel='공연',
         venue='강동아트센터 스튜디오 #1', start='2026-12-22', end='2026-12-22',
         period='2026-12-22(화)', time='19:30 (약 60분)',
         age='8세 이상', fee='무료 (GAC 베스티클럽 회원 70명, 1인 1매)',
         desc='소리꾼 이자람과 함께 판소리를 이야기로 풀어보는 회원 특강.',
         link=G + '258499', status='확정(강동문화재단)'),
    dict(name='EON : 영겁, 시간을 초월하는 긴 시간', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-23', end='2026-12-23',
         period='2026-12-23(수)', time='20:00 (약 90분)',
         age='8세 이상', fee='전석 20,000원',
         desc='국악과 미디어아트를 겹친 대관 공연.',
         link=G + '258561', status='확정(강동문화재단)'),
    dict(name='2026 카즈미 타테이시 트리오 내한공연 — 크리스마스, 재즈를 만나다', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-24', end='2026-12-24',
         period='2026-12-24(목)', time='19:30',
         age='만 7세 이상', fee='VIP석 88,000원 · R석 77,000원 · S석 66,000원 · A석 55,000원',
         desc='재즈 피아니스트 카즈미 타테이시 트리오의 크리스마스 이브 공연.',
         link=G + '258456', status='확정(강동문화재단)'),
    dict(name='가족음악극 <용궁에서 온 편지>', kind='performance', tlabel='공연',
         venue='강동아트센터 소극장 드림', start='2026-12-25', end='2026-12-25',
         period='2026-12-25(금)', time='14:00 · 17:00 (약 60분)',
         age='48개월 이상', fee='전석 50,000원',
         desc='판소리 <수궁가>에 오케스트라와 배우 연기를 더한 가족 음악극. 밀레니엄심포니오케스트라 연주.',
         link=G + '258542', status='확정(강동문화재단)'),
    dict(name='2026 송년음악회 <KBS교향악단 & 백건우>', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2026-12-29', end='2026-12-29',
         period='2026-12-29(화)', time='19:30 (약 120분)',
         age='8세 이상', fee='R석 120,000원 · S석 90,000원 · A석 70,000원',
         desc='조너선 노트 지휘 KBS교향악단과 피아니스트 백건우. 모차르트 피아노 협주곡 25번과 베토벤 교향곡 9번 <합창>.',
         link=G + '258528', status='확정(강동문화재단)'),
    # ── 1월 공연 ──
    dict(name='뮤지컬 <장수탕 선녀님>', kind='performance', tlabel='공연',
         venue='강동아트센터 대극장 한강', start='2027-01-23', end='2027-01-24',
         period='2027-01-23(토)~01-24(일)', time='11:00 · 14:00 · 16:00 (약 60분)',
         age='만 24개월 이상', fee='R석 66,000원 · S석 44,000원',
         desc='백희나 그림책 원작. 한국뮤지컬어워즈 아동·가족 뮤지컬상 수상작으로 겨울방학에 올린다. 예매 2026-12-15 14시.',
         link=G + '258558', status='확정(강동문화재단)'),
]


def ym(d):
    return d.strftime('%Y-%m')


def months_of(a, b):
    y, m = a.year, a.month
    out = []
    while (y, m) <= (b.year, b.month):
        out.append(f'{y:04d}-{m:02d}')
        m += 1
        if m > 12:
            y += 1; m = 1
    return out


def main():
    out = []
    for e in E:
        a = date.fromisoformat(e['start']); b = date.fromisoformat(e['end'])
        if b < TODAY or b > LIMIT:
            continue
        out.append({
            'tlabel': e['tlabel'], 'kind': e['kind'], 'name': e['name'], 'region': '강동구',
            'venue': e['venue'], 'address': ADDR, 'period': e['period'], 'time': e.get('time', ''),
            'age': e.get('age', '전 연령 관람가'), 'fee': e.get('fee', '요금 확인 필요'),
            'desc': e['desc'], 'link': e['link'], 'status': e['status'],
            'months': months_of(a, b), 'exh': bool(e.get('exh')),
            'lat': LAT, 'lng': LNG, 'drive_min': DRIVE,
            'start': e['start'], 'end': e['end'],
        })
    out.sort(key=lambda r: (r['start'], r['name']))
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
    from collections import Counter
    print('events', len(out), Counter(e['kind'] for e in out), sorted(Counter(m for e in out for m in e['months']).items()))
    print('undefined/fee-check', sum(1 for e in out if 'undefined' in json.dumps(e, ensure_ascii=False)))


if __name__ == '__main__':
    main()
