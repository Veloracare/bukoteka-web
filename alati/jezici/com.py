#!/usr/bin/env python3
"""bukoteka.com (Ivan 7. 12. 2026.: „Preseli na .com”): naslovnica s izborom jezika, sitemap i robots za .com.
Datoteke su u com/; Worker (termino, worker/server.mjs) ih poslužuje na bukoteka.com/, /sitemap.xml i /robots.txt,
a jezične mape sl/ sr/ bs/ cg/ na bukoteka.com/<jezik>/. Iz sitemap.xml (bukoteka.hr) miče adrese tih jezika.
Upotreba (iz korijena weba, nakon prevedi.py i djelatnosti.py): python3 -I alati/jezici/com.py"""
import os, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JEZ = ['sl', 'sr', 'bs', 'cg']
SLUGS = ['za-frizere', 'za-barbere', 'za-vulkanizere', 'za-groomere', 'za-masazu', 'za-osobne-trenere', 'za-kozmeticare', 'za-nokte']
DAN = datetime.date.today().isoformat()
HL = {'sl': 'sl', 'sr': 'sr-Latn', 'bs': 'bs', 'cg': 'cnr'}
KARTICE = [  # (adresa, jezik, zemlja, opis na tom jeziku, hreflang)
    ('/sl/', 'Slovenščina', 'Slovenija', 'Urnik terminov in spletne rezervacije za salone.', 'sl'),
    ('/sr/', 'Srpski', 'Srbija', 'Raspored termina i online zakazivanje za salone.', 'sr-Latn'),
    ('/bs/', 'Bosanski', 'Bosna i Hercegovina', 'Raspored termina i online zakazivanje za salone.', 'bs'),
    ('/cg/', 'Crnogorski', 'Crna Gora', 'Raspored termina i online zakazivanje za salone.', 'cnr'),
    ('https://bukoteka.hr/', 'Hrvatski', 'Hrvatska', 'Raspored termina i online rezervacije za salone.', 'hr'),
    ('https://bukoteka.hr/?lang=en', 'English', 'Other countries', 'Appointment book and online booking for salons.', 'en'),
]

def naslovnica():
    alt = '\n'.join([f'<link rel="alternate" hreflang="{HL[k]}" href="https://bukoteka.com/{k}/">' for k in JEZ]
                    + ['<link rel="alternate" hreflang="hr" href="https://bukoteka.hr/">', '<link rel="alternate" hreflang="x-default" href="https://bukoteka.com/">'])
    li = ''.join(f'<li><a href="{u}" hreflang="{h}"><b>{j}</b><span class="z">{z}</span><span class="o">{o}</span></a></li>' for u, j, z, o, h in KARTICE)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Bukoteka · raspored termina za salone · urnik terminov · appointment book</title>
<meta name="description" content="Bukoteka: raspored termina i online zakazivanje za salone u Srbiji, BiH, Crnoj Gori i Hrvatskoj · urnik terminov za salone v Sloveniji. 30 dana besplatno.">
<meta name="theme-color" content="#eca49d">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="https://bukoteka.com/">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bukoteka">
<meta property="og:title" content="Bukoteka · raspored termina za salone">
<meta property="og:url" content="https://bukoteka.com/">
<meta property="og:image" content="https://bukoteka.hr/og-image.png">
<style>
@font-face{{font-family:'Bricolage Grotesque';src:url('/fonts/bricolage-grotesque.woff2?v=1') format('woff2');font-weight:400 600;font-display:swap}}
:root{{--font:'Bricolage Grotesque',system-ui,-apple-system,'Segoe UI',sans-serif;--ink:#292b30;--muted:#66626a;--bg:#f6f3f0;--accent:#eca49d;--accent-soft:#fbe9e6}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.5 var(--font);min-height:100vh;display:flex;flex-direction:column}}
main{{width:min(760px,92vw);margin:0 auto;padding:48px 0 32px;flex:1}}
.brand{{display:flex;align-items:center;gap:10px;font-weight:600;font-size:24px;letter-spacing:-.02em;margin-bottom:40px}}
h1{{font-size:clamp(32px,6vw,52px);line-height:1.05;letter-spacing:-.035em;margin:0 0 12px}}h1 em{{font-style:normal;color:#9b4a40}}
.lead{{color:var(--muted);font-size:18px;margin:0 0 32px}}
ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}}
li a{{display:flex;flex-direction:column;gap:2px;padding:18px 20px;background:#fff;border-radius:20px;text-decoration:none;color:var(--ink);box-shadow:0 1px 2px rgba(41,43,48,.06),0 6px 20px rgba(41,43,48,.06);transition:transform .18s,box-shadow .18s}}
li a:hover,li a:focus-visible{{transform:translateY(-2px);box-shadow:0 2px 4px rgba(41,43,48,.08),0 12px 28px rgba(41,43,48,.1);outline:none}}
li b{{font-size:20px;letter-spacing:-.01em}}.z{{font-size:13px;font-weight:600;color:#9b4a40;text-transform:uppercase;letter-spacing:.06em}}.o{{color:var(--muted);font-size:14px;margin-top:6px}}
footer{{width:min(760px,92vw);margin:0 auto;padding:24px 0 40px;color:var(--muted);font-size:13px}}footer a{{color:inherit}}
</style>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"Bukoteka","url":"https://bukoteka.com/","inLanguage":["sl","sr-Latn","bs","cnr","hr","en"]}}</script>
</head>
<body>
<main>
  <div class="brand"><img src="/favicon.svg" width="38" height="38" alt=""><span>bukoteka</span></div>
  <h1>Svi termini na jednom mjestu.<br><em>Vsi termini na enem mestu.</em></h1>
  <p class="lead">Odaberi jezik · Izberi jezik · Choose your language</p>
  <ul>{li}</ul>
</main>
<footer><strong>Bukoteka</strong> · Velora · <a href="/privatnost">Zaštita privatnosti</a> · <a href="/uvjeti">Uvjeti korištenja</a> · <a href="/podrska">Podrška</a></footer>
</body>
</html>
'''

def sitemap_com():
    adr = ['https://bukoteka.com/'] + [f'https://bukoteka.com/{k}/' for k in JEZ] + [f'https://bukoteka.com/{k}/{s}' for k in JEZ for s in SLUGS]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{a}</loc><lastmod>{DAN}</lastmod></url>\n' for a in adr) + '</urlset>\n'

if __name__ == '__main__':
    open(os.path.join(ROOT, 'com', 'index.html'), 'w', encoding='utf-8').write(naslovnica())
    open(os.path.join(ROOT, 'com', 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap_com())
    open(os.path.join(ROOT, 'com', 'robots.txt'), 'w', encoding='utf-8').write('User-agent: *\nAllow: /\n\nSitemap: https://bukoteka.com/sitemap.xml\n')
    p = os.path.join(ROOT, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
    s = re.sub(r'  <url><loc>https://bukoteka\.hr/(sl|sr|bs|cg)/[^<]*</loc>[^\n]*\n', '', s)
    open(p, 'w', encoding='utf-8').write(s)
    print('com/index.html, com/sitemap.xml, com/robots.txt; sitemap.xml bez SL/SR/BS/CG')
