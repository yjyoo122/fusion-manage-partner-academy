"""Generate docs/index.html: the language "door" page (GitHub Pages landing).

One question only: which language? Each card is written entirely in its own language,
shows a preview of that language's cover, and opens the guide in that language.
python tools/landing.py [--date YYYY-MM-DD]"""
import os, sys, json, base64, html, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
CONTENT = os.path.join(ROOT, 'src', 'content')
REPO = 'https://github.com/yjyoo122/fusion-manage-partner-academy'
LOGO = os.path.join(ROOT, 'src', 'assets', 'autodesk-logo-primary-rgb-white.svg')
args = sys.argv[1:]
DATE = args[args.index('--date') + 1] if '--date' in args else datetime.date.today().isoformat()
VERSION = open(os.path.join(ROOT, 'VERSION'), encoding='utf-8').read().strip()
e = html.escape


def load(code):
    p = os.path.join(CONTENT, code + '.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None


def md(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(s))


base = load('ko') or load('ja')
LANGS = base['meta']['langs']
SOON = {'en': {'title': 'Fusion Manage partner implementation guide', 'cta': 'Coming soon'}}
BADGE = {'ko': ('마지막으로 본 언어', '추천'), 'ja': ('前回の言語', 'おすすめ'), 'en': ('Last used', 'Suggested')}
CTA = {'ko': '가이드 열기', 'ja': 'ガイドを開く', 'en': 'Open the guide'}
SUM = {'ko': '비공식 참고 자료입니다. 사용 전에 꼭 읽어 주십시오.', 'ja': '非公式の参考資料です。ご利用前に必ずお読みください。', 'en': 'Unofficial reference. Please read before use.'}

cards, discs, codes = [], [], []
for l in LANGS:
    c, lab = l['code'], l['label']
    lc = load(c)
    live = bool(lc) and os.path.exists(os.path.join(DOCS, c, 'index.html'))
    img = f'assets/door-{c}.png' if os.path.exists(os.path.join(DOCS, 'assets', f'door-{c}.png')) else ''
    title = (lc['cover']['title'].replace('*', '').replace('\n', ' ') if lc and 'cover' in lc else SOON.get(c, {}).get('title', ''))
    last, sugg = BADGE.get(c, ('Last used', 'Suggested'))
    pic = f'<img src="{img}" alt="">' if img else ''
    cta = (e(CTA.get(c, 'Open')) + ' →') if live else e(SOON.get(c, {}).get('cta', 'Coming soon'))
    inner = (f'<div class="pic">{pic}<span class="badge b-last">{e(last)}</span><span class="badge b-sugg">{e(sugg)}</span></div>'
             f'<div class="meta"><div class="lang">{e(lab)}</div><div class="ttl">{e(title)}</div><div class="cta">{cta}</div></div>')
    if live:
        cards.append(f'<a class="door" lang="{c}" data-l="{c}" href="{c}/">{inner}</a>')
        codes.append(c)
        DS = lc['meta']['disclaimer']
        items = ''.join('<li>' + md(t) + '</li>' for t in DS['items'])
        discs.append(f'<details class="dl" lang="{c}" data-l="{c}"><summary><span class="sl">{e(lab)}</span><span class="ss">{e(SUM.get(c, ""))}</span></summary>'
                     f'<h3>{e(DS["title"]).replace("*", "")}</h3><ol>{items}</ol></details>')
    else:
        cards.append(f'<div class="door soon" lang="{c}" data-l="{c}" aria-disabled="true">{inner}</div>')

arch = []
ad = os.path.join(DOCS, 'archive')
if os.path.isdir(ad):
    for v in sorted(os.listdir(ad), key=lambda x: int(re.sub(r'\D', '', x) or 0), reverse=True):
        for l in LANGS:
            if os.path.exists(os.path.join(ad, v, l['code'], 'index.html')):
                arch.append(f'<a href="archive/{v}/{l["code"]}/">{e(v)} · {e(l["label"])}</a>')

WARN_SVG = ('<svg class="wico" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6 L60 56 H4 Z" fill="#D34621" stroke="#D34621" stroke-width="4" stroke-linejoin="round"/>'
            '<rect x="29" y="22" width="6" height="18" rx="3" fill="#fff"/><circle cx="32" cy="47" r="3.6" fill="#fff"/></svg>')
LOGO_B64 = base64.b64encode(open(LOGO, 'rb').read()).decode()
CSS = """
:root{--k:#000;--w:#fff;--y:#FFFF00;--sl:#666;--sl2:#C9C9C9;--red:#D34621;--redbg:#FFDDCD}
*{box-sizing:border-box}
body{margin:0;background:var(--k);color:var(--w);font-family:"Artifakt Element","Noto Sans KR","Noto Sans JP","Malgun Gothic","Yu Gothic UI","Meiryo",Arial,sans-serif;line-height:1.6;word-break:keep-all}
[lang="ja"]{word-break:normal;line-break:strict}
.sky{position:fixed;inset:0;z-index:0;pointer-events:none;background:
 radial-gradient(1px 1px at 12% 18%,#fff9,transparent 60%),radial-gradient(1px 1px at 82% 12%,#fff8,transparent 60%),
 radial-gradient(1.5px 1.5px at 64% 32%,#fffa,transparent 60%),radial-gradient(1px 1px at 28% 72%,#fff7,transparent 60%),
 radial-gradient(1px 1px at 92% 64%,#fff8,transparent 60%),radial-gradient(1px 1px at 46% 88%,#fff6,transparent 60%),
 radial-gradient(1.5px 1.5px at 6% 52%,#fff9,transparent 60%),radial-gradient(1px 1px at 74% 82%,#fff7,transparent 60%)}
.wrap{position:relative;z-index:1;max-width:1240px;margin:0 auto;padding:40px 48px 64px}
.top img{width:150px;display:block}
h1{font-family:"Artifakt Legend","Artifakt Element",Arial,sans-serif;font-size:44px;line-height:52px;margin:40px 0 8px;letter-spacing:-.01em}
.q{font-size:18px;color:var(--sl2);margin:0 0 32px}
.q b{color:var(--y);font-weight:700}
.doors{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.door{display:block;background:#0b0b0b;border:1px solid #333;border-radius:0 24px 0 0;overflow:hidden;color:var(--w);text-decoration:none;transition:transform .25s,border-color .25s}
a.door:hover,a.door:focus-visible{transform:translateY(-6px);border-color:var(--y);outline:none}
.door .pic{position:relative;aspect-ratio:16/9;background:#111;overflow:hidden}
.door .pic img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s}
a.door:hover .pic img{transform:scale(1.04)}
.door.soon{opacity:.55;cursor:default}
.badge{position:absolute;top:12px;left:12px;font-size:12px;font-weight:700;padding:4px 10px;border-radius:4px;display:none}
.b-last{background:var(--y);color:var(--k)} .b-sugg{background:var(--w);color:var(--k)}
.door.is-last .b-last{display:inline-block} .door.is-sugg:not(.is-last) .b-sugg{display:inline-block}
.door.is-last,.door.is-sugg{border-color:#777}
.meta{padding:20px 22px 24px}
.lang{font-family:"Artifakt Legend","Artifakt Element","Noto Sans KR","Noto Sans JP",Arial,sans-serif;font-size:34px;line-height:40px;font-weight:700}
.ttl{color:var(--sl2);font-size:14px;line-height:22px;margin:6px 0 18px;min-height:44px}
.cta{display:inline-block;background:var(--y);color:var(--k);font-weight:700;padding:10px 18px;border-radius:4px}
.door.soon .cta{background:transparent;color:var(--sl2);border:1px dashed #666}
.warnbox{margin-top:48px;background:var(--redbg);color:var(--k);border:3px solid var(--red);border-radius:0 24px 0 0;padding:28px 32px 20px;display:grid;grid-template-columns:72px 1fr;gap:20px}
.wico{width:64px;height:64px}
.warnbox h2{margin:2px 0 4px;color:var(--red);font-size:24px;line-height:32px}
.warnbox .sub{margin:0 0 14px;font-weight:700}
.dl{border-top:1px solid #e9a98f}
.dl summary{cursor:pointer;list-style:none;display:flex;gap:16px;align-items:baseline;padding:12px 0;font-weight:700}
.dl summary::-webkit-details-marker{display:none}
.dl summary::before{content:"+";color:var(--red);font-size:20px;width:14px}
.dl[open] summary::before{content:"\\2212"}
.dl .sl{min-width:72px;color:var(--red)}
.dl h3{margin:4px 0 8px;font-size:17px}
.dl ol{margin:0 0 16px;padding-left:22px} .dl li{margin-bottom:6px;font-size:14px;line-height:22px}
footer{margin-top:40px;color:var(--sl2);font-size:13px;display:flex;flex-wrap:wrap;gap:8px 24px;align-items:baseline}
footer a{color:var(--sl2)} footer .v{color:var(--y);font-weight:700}
.arch{margin-top:8px;font-size:12px} .arch a{color:#999;margin-right:14px}
@media(max-width:900px){.wrap{padding:28px 20px 48px}.doors{grid-template-columns:1fr}h1{font-size:32px;line-height:40px}.warnbox{grid-template-columns:1fr;padding:22px 20px}}
@media(prefers-reduced-motion:reduce){.door,.door .pic img{transition:none}}
"""
JS = """
(function(){var codes=__CODES__,last=null;try{last=localStorage.getItem('fmacad:lang')}catch(x){}
var nav=(navigator.languages||[navigator.language||'']).map(function(x){return String(x).slice(0,2).toLowerCase()});
var sugg=nav.filter(function(x){return codes.indexOf(x)>=0})[0]||null;
document.querySelectorAll('.door').forEach(function(d){var c=d.getAttribute('data-l');if(c===last)d.classList.add('is-last');if(c===sugg)d.classList.add('is-sugg');});
var open=(codes.indexOf(last)>=0?last:null)||sugg||codes[0];
document.querySelectorAll('.dl').forEach(function(d){if(d.getAttribute('data-l')===open)d.open=true;});
var first=document.querySelector('.door.is-last')||document.querySelector('.door.is-sugg');
if(first){var p=first.parentNode;p.insertBefore(first,p.firstChild);}
})();
""".replace('__CODES__', json.dumps(codes))

page = ('<!DOCTYPE html>\n<html lang="mul"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>Fusion Manage Partner Academy · v{e(VERSION)}</title><meta name="robots" content="noindex"><style>{CSS}</style></head>'
        '<body><div class="sky"></div><div class="wrap">'
        f'<div class="top"><img alt="Autodesk" src="data:image/svg+xml;base64,{LOGO_B64}"></div>'
        '<h1>Fusion Manage Partner Academy</h1>'
        '<p class="q"><b>언어를 선택하세요</b> · <b>言語を選択してください</b> · <b>Choose your language</b></p>'
        f'<div class="doors">{"".join(cards)}</div>'
        f'<section class="warnbox" role="note">{WARN_SVG}<div>'
        '<h2>비공식 참고 자료 · 非公式の参考資料 · Unofficial reference</h2>'
        '<p class="sub">Autodesk 공식 자료 아님 · Autodesk 公式資料ではありません · Not Autodesk material</p>'
        f'{"".join(discs)}</div></section>'
        f'<footer><span class="v">v{e(VERSION)} · {e(DATE)}</span><a href="{REPO}/blob/main/CHANGELOG.md">Changelog</a>'
        f'<a href="{REPO}/releases">Releases</a><a href="{REPO}">GitHub</a></footer>'
        + (f'<div class="arch">{"".join(arch)}</div>' if arch else '')
        + f'</div><script>{JS}</script></body></html>')
os.makedirs(DOCS, exist_ok=True)
open(os.path.join(DOCS, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(DOCS, '.nojekyll'), 'w').close()
print('landing v' + VERSION, 'live langs:', codes, 'archive:', len(arch))
