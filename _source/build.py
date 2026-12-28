# -*- coding: utf-8 -*-
"""youtube.acns.co.kr 생성: python3 _source/build.py [--fetch]
--fetch: 유튜브 공개 RSS에서 최신 영상 목록(_source/latest.json)을 새로 받음"""
import html, json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from data import GROUPS, PRODUCTS
E = html.escape
BASE = "https://youtube.acns.co.kr/"; SOL = "https://solutions.acns.co.kr"
CH = "https://www.youtube.com/@acns123"; SUB = CH + "?sub_confirmation=1"
FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=UC4zQUcMGoNQ6Vhi7322pZ6A"
LATEST = os.path.join(HERE, "latest.json")

def fetch():
    ns = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015"}
    with urllib.request.urlopen(FEED, timeout=30) as r:
        root = ET.fromstring(r.read())
    out = []
    for e in root.findall("a:entry", ns):
        i = e.findtext("y:videoId", "", ns)
        t = re.sub(r"\s*#\S+", "", e.findtext("a:title", "", ns)).strip()
        d = e.findtext("a:published", "", ns)[:10]
        if re.fullmatch(r"[\w-]{11}", i) and t and re.fullmatch(r"\d{4}-\d\d-\d\d", d):
            out.append({"id": i, "title": t, "date": d, "short": "/shorts/" in e.find("a:link", ns).get("href", "")})
    if len(out) < 3:
        raise SystemExit("최신 영상 목록이 비정상적으로 적어 기존 목록 유지")
    with open(LATEST, "w", encoding="utf-8") as f:
        json.dump(out[:6], f, ensure_ascii=False, indent=1); f.write("\n")

if "--fetch" in sys.argv:
    fetch()
latest = json.load(open(LATEST, encoding="utf-8"))

mmss = lambda n: f"{n // 60}:{n % 60:02d}"
watch = lambda i: f"https://www.youtube.com/watch?v={i}"
utm = "?utm_source=youtube_site&utm_medium=referral&utm_campaign=video_hub"
def thumb(i, alt="", eager=False):
    return f'<img src="https://i.ytimg.com/vi/{i}/mqdefault.jpg" alt="{E(alt)}" width="320" height="180"{"" if eager else " loading=\"lazy\""}>'

def card(i, title, sec, page, sub="", label="글로 읽기"):
    more = f'<p class="more"><a href="{E(page + utm)}">{label}<span class="vh">: {E(title)}</span></a></p>' if page else ""
    return (f'<li><a class="v" href="{watch(i)}"><span class="th">{thumb(i)}<span class="len">{mmss(sec)}</span></span>'
            f'<strong>{E(title)}</strong></a>{f"<p>{E(sub)}</p>" if sub else ""}{more}</li>')

n = sum(len(g[3]) for g in GROUPS) + len(PRODUCTS)
TITLE = "ACNS 유튜브 | 전자문서·개인정보 업무 질문을 1분 영상으로"
DESC = f"(주)에이씨엔에스 공식 유튜브 영상 안내. N2SF 등급 분류, 정보공개 마스킹, AI 투입 전 점검 등 업무 질문별 영상과 제품 소개 영상 {n}편을 찾아볼 수 있습니다."
items = [(t, f"{SOL}/videos/{p}.html" if p else watch(i)) for g in GROUPS for i, t, s, p in g[3]] + [(f"{a} · {b}", f"{SOL}/products/{sl}.html") for i, a, b, s, sl in PRODUCTS]
ORG = {"@type": "Organization", "@id": "https://www.acns.co.kr/#org", "name": "(주)에이씨엔에스", "alternateName": ["ACNS", "에이씨엔에스"], "url": "https://www.acns.co.kr", "logo": BASE + "assets/logo-horizontal-kr.png", "sameAs": [CH, "https://blog.naver.com/forforest", SOL + "/"]}
LD = {"@context": "https://schema.org", "@graph": [ORG,
  {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "ACNS 유튜브 영상 안내", "inLanguage": "ko", "publisher": {"@id": ORG["@id"]}},
  {"@type": "CollectionPage", "@id": BASE + "#page", "url": BASE, "name": TITLE, "description": DESC, "inLanguage": "ko", "isPartOf": {"@id": BASE + "#website"}, "publisher": {"@id": ORG["@id"]},
   "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": a, "url": b} for k, (a, b) in enumerate(items)]}}]}

groups = "".join(f'<section id="{k}" aria-labelledby="h-{k}"><div class="wrap"><h2 id="h-{k}">{E(t)}</h2><p class="lead">{E(s)}</p><ul class="vids">'
                 + "".join(card(i, a, sec, f"{SOL}/videos/{p}.html" if p else None) for i, a, sec, p in vs) + "</ul></div></section>\n" for k, t, s, vs in GROUPS)
prods = "".join(card(i, a, sec, f"{SOL}/products/{sl}.html", b, "제품 자세히") for i, a, b, sec, sl in PRODUCTS)
news = "".join(f'<li><time datetime="{x["date"]}">{x["date"][5:].replace("-", ".")}</time><a href="{"https://www.youtube.com/shorts/" + x["id"] if x["short"] else watch(x["id"])}">{E(x["title"])}</a></li>' for x in latest)
nav = "".join(f'<li><a href="#{k}">{E(l)}</a></li>' for k, l in [("grade", "등급·정보공개"), ("find", "개인정보 찾기"), ("mask", "출력 마스킹"), ("ai", "AI 활용"), ("log", "이력·증적"), ("products", "제품 소개")])
F = GROUPS[0][3][0]

PAGE = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' https://www.googletagmanager.com; connect-src https://www.googletagmanager.com https://*.google-analytics.com https://*.analytics.google.com; img-src 'self' https://i.ytimg.com https://www.googletagmanager.com https://*.google-analytics.com; style-src 'self' https://cdn.jsdelivr.net; font-src https://cdn.jsdelivr.net; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<link rel="canonical" href="{BASE}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="(주)에이씨엔에스(ACNS)">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:url" content="{BASE}">
<meta property="og:locale" content="ko_KR">
<meta property="og:image" content="{BASE}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="assets/style.css">
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False).replace("</", "<\\/")}</script>
</head>
<body>
<a class="skip" href="#main">본문 바로가기</a>
<header><div class="wrap"><a href="https://www.acns.co.kr"><img src="assets/logo-horizontal-kr.png" alt="에이씨엔에스(ACNS) 홈페이지" width="166" height="28"></a><a class="chan" href="{CH}">유튜브 채널로 이동</a></div></header>
<main id="main">
<div class="hero"><div class="wrap">
<div><h1>전자문서 업무 질문,<br>1분 영상으로 답합니다</h1>
<p>보안등급, 정보공개, 개인정보 마스킹까지. 담당자가 자주 묻는 질문별로 영상을 골라 보세요.</p>
<p class="btns"><a class="btn" href="{SUB}">ACNS 채널 구독</a><a class="txt" href="#grade">질문으로 찾기</a></p></div>
<a class="v big" href="{watch(F[0])}"><span class="th">{thumb(F[0], eager=True).replace("mqdefault", "maxresdefault")}<span class="len">{mmss(F[2])}</span></span><strong>{E(F[1])}</strong></a>
</div></div>
<nav aria-label="영상 주제"><div class="wrap"><ul>{nav}</ul></div></nav>
{groups}<section id="products" aria-labelledby="h-products"><div class="wrap"><h2 id="h-products">제품을 영상으로 먼저 보기</h2><p class="lead">ACNS 전자문서 솔루션 8종 소개</p><ul class="vids">{prods}</ul></div></section>
<section id="new" aria-labelledby="h-new"><div class="wrap"><h2 id="h-new">새로 올라온 영상</h2><ul class="news">{news}</ul><p class="more"><a href="{CH}">채널에서 전체 보기</a></p></div></section>
<section class="end" aria-labelledby="h-end"><div class="wrap"><h2 id="h-end">우리 기관 문서로 확인해 보고 싶다면</h2><p>공개·시험용 문서로 먼저 확인하실 수 있습니다.</p><p class="btns"><a class="btn" href="https://www.acns.co.kr/support.html?type=sales">도입 문의하기</a><a class="txt" href="{SOL}/{utm}">솔루션 안내 사이트</a></p></div></section>
</main>
<footer><div class="wrap"><p>(주)에이씨엔에스(ACNS) 공식 영상 안내 · <a href="https://www.acns.co.kr">www.acns.co.kr</a> · <a href="mailto:docu@acns.co.kr">docu@acns.co.kr</a> · <a href="https://blog.naver.com/forforest">ACNS 전자문서 정답노트(블로그)</a></p><p>영상은 제작 당시의 기능과 화면을 설명합니다. 최신 제품 범위는 솔루션 안내 사이트에서 확인하시기 바랍니다.</p><p>© 2026 ACNS Corporation. All rights reserved.</p></div></footer>
<script src="assets/stats.js" defer></script>
</body>
</html>
'''
def redirect(to, msg):
    return f'<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{msg}</title><meta name="robots" content="noindex, follow"><meta http-equiv="refresh" content="0; url={to}"></head><body><p>{msg}. 자동으로 이동하지 않으면 <a href="{to}">여기를 눌러 주세요</a>.</p></body></html>\n'

def w(p, t):
    p = os.path.join(ROOT, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(t)
w("index.html", PAGE)
w("go/index.html", redirect(CH, "ACNS 유튜브 채널로 이동 중입니다"))
w("404.html", redirect(BASE, "ACNS 영상 안내로 이동 중입니다"))
w("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>{BASE}</loc><lastmod>{max([x["date"] for x in latest] + ["2026-12-28"])}</lastmod></url>\n</urlset>\n')
w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
print("ok", n)
