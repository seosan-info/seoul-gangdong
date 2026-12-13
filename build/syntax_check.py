#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""index.html·guide/*.html 의 모든 <script> 블록을 esprima 로 파싱해 문법오류를 센다."""
import glob, json, re, sys
import esprima

ROOT = '/workspace/work/seoul-gangdong'
files = [ROOT + '/index.html'] + sorted(glob.glob(ROOT + '/guide/**/*.html', recursive=True))
total = bad = 0
errs = []
for f in files:
    s = open(f, encoding='utf-8').read()
    for i, m in enumerate(re.finditer(r'<script([^>]*)>(.*?)</script>', s, re.S)):
        attrs, raw = m.group(1), m.group(2)
        if 'src=' in attrs:
            continue
        code = raw.strip()
        if not code:
            continue
        if 'ld+json' in attrs:
            total += 1
            try:
                json.loads(code)
            except Exception as e:
                bad += 1
                errs.append((f.replace(ROOT, ''), i, 'JSON-LD ' + str(e)[:120]))
            continue
        total += 1
        try:
            esprima.parseScript(code)
        except Exception as e:
            bad += 1
            errs.append((f.replace(ROOT, ''), i, str(e)[:160]))
print(json.dumps({'files': len(files), 'scripts': total, 'errors': bad, 'detail': errs[:10]}, ensure_ascii=False))
sys.exit(1 if bad else 0)
