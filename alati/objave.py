"""Rubrika „Objave” (blog) na bukoteka.hr, u stilu teke (bilježnice).

Izvori su u objave/izvori/*.md: zaglavlje (ključ: vrijednost) do prvog praznog retka, zatim tekst.
Podržano: ## podnaslov, - popis, **podebljano**, [tekst](poveznica), prazni redak = novi odlomak.
Ključevi: naslov, opis (meta, do ~155 znakova), datum (GGGG-MM-DD), slug, oznaka, objavljeno (da/ne).
Stil se preuzima sa stranice za-frizere.html (isto zaglavlje i dizajn kao stranice djelatnosti). Pokretanje iz korijena repoa:
    python3 alati/objave.py
Pravilo sadržaja: tvrdnje samo o onome što aplikacija danas radi (vidi FAQ na naslovnici i .claude/skills).
"""
import html, json, re, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
LP = (ROOT / 'za-frizere.html').read_text(encoding='utf-8')
STYLE = re.search(r'<style>.*?</style>', LP, re.S).group(0)
SRC = ROOT / 'objave' / 'izvori'
OUT = ROOT / 'objave'
MJ = ['siječnja', 'veljače', 'ožujka', 'travnja', 'svibnja', 'lipnja', 'srpnja', 'kolovoza', 'rujna', 'listopada', 'studenoga', 'prosinca']

EXTRA = """<style>
.teka-head .meta{color:#2a2b30b3;font-size:15px;margin:0}
.teka-head h1{max-width:20ch}
.teka-head + .tight{padding-top:clamp(32px,5vw,56px)}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0;padding:0;list-style:none}
.pills li a{display:inline-block;background:#fffefb;border-radius:999px;padding:8px 14px;font-size:15px;font-weight:600;color:var(--ink);text-decoration:none;box-shadow:0 1px 3px #0000001a}
.pills li a:hover{background:var(--soft,#f7e5e3)}
.teka{position:relative;max-width:760px;margin:24px auto 0;background:#fffdf8;border-radius:6px 22px 22px 6px;box-shadow:0 2px 10px #00000014;
  padding:32px 26px 32px 64px;
  background-image:linear-gradient(90deg,transparent 46px,#e9a29b 46px,#e9a29b 48px,transparent 48px),repeating-linear-gradient(180deg,transparent 0,transparent 31px,#dfe8ef 31px,#dfe8ef 32px);
  background-position:0 0,0 36px;line-height:32px;font-size:17.5px}
.teka:before{content:'';position:absolute;left:16px;top:28px;bottom:28px;width:12px;background:radial-gradient(circle,#e8e1d8 5px,transparent 6px) 0 0/12px 64px repeat-y}
.teka p,.teka ul,.teka ol{margin:0 0 32px}
.teka h2{font-size:23px;line-height:32px;margin:0 0 32px;color:var(--brick,#a8524a)}
.teka ul{padding-left:22px}.teka li{margin:0}
.teka strong{background:linear-gradient(180deg,transparent 55%,#f7e5e3 55%)}
.teka .potpis{font-style:italic;color:var(--muted)}
@media(max-width:640px){.teka{padding:32px 16px 32px 44px;font-size:16.5px;background-image:linear-gradient(90deg,transparent 30px,#e9a29b 30px,#e9a29b 32px,transparent 32px),repeating-linear-gradient(180deg,transparent 0,transparent 31px,#dfe8ef 31px,#dfe8ef 32px)}.teka:before{left:8px;width:10px}}
.ob-list{list-style:none;padding:0;margin:24px 0 0;display:grid;gap:16px}
.ob-list a{display:block;background:#fffdf8;border-radius:6px 18px 18px 6px;box-shadow:0 1px 4px #00000014;padding:20px 22px 20px 30px;text-decoration:none;color:var(--ink);border-left:3px solid #e9a29b}
.ob-list b{display:block;font-size:20px;line-height:1.3;margin-bottom:6px}
.ob-list span{color:var(--muted);font-size:15px}
.ob-cta{max-width:760px;margin:28px auto 0}
</style>"""


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', t)
    return t


def md(body):
    out = []
    for blk in re.split(r'\n\s*\n', body.strip()):
        lines = blk.strip().split('\n')
        if lines[0].startswith('## '):
            out.append(f'<h2>{inline(lines[0][3:])}</h2>')
            lines = lines[1:]
            if not lines:
                continue
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in lines) + '</ul>')
        elif lines[0].startswith('— '):
            out.append(f'<p class="potpis">{inline(" ".join(lines)[2:])}</p>')
        else:
            out.append(f'<p>{inline(" ".join(lines))}</p>')
    return '\n'.join(out)


def load():
    posts = []
    for f in sorted(SRC.glob('*.md')):
        head, body = f.read_text(encoding='utf-8').split('\n\n', 1)
        meta = dict(l.split(':', 1) for l in head.strip().split('\n'))
        meta = {k.strip(): v.strip() for k, v in meta.items()}
        if meta.get('objavljeno', 'da') != 'da':
            continue
        meta['body'] = body
        meta['d'] = datetime.date.fromisoformat(meta['datum'])
        posts.append(meta)
    posts.sort(key=lambda p: p['d'], reverse=True)
    return posts


def hrdate(d):
    return f"{d.day}. {MJ[d.month - 1]} {d.year}."


def shell(title, desc, url, body, ld, ogtype='article'):
    e = html.escape
    return f"""<!doctype html>
<html lang="hr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#eca49d">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Bukoteka">
<meta property="og:locale" content="hr_HR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://bukoteka.hr/og-image.png">
<meta name="twitter:card" content="summary_large_image">
{STYLE}
{EXTRA}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Bukoteka"><img class="brandicon" src="/favicon.svg" width="34" height="34" alt=""><span>bukoteka</span></a>
    <div class="topnav"><a class="btn btn-accent btn-small" href="/#kontakt">Kontakt</a></div>
  </div>
</header>
<main>
{body}
<section class="tight">
  <div class="wrap" style="max-width:792px">
    <h2>Za sve koji rade po terminima<span class="dot">.</span></h2>
    <ul class="pills djel"><li><a href="/za-frizere">Frizeri</a></li><li><a href="/za-kozmeticare">Kozmetičari</a></li><li><a href="/za-nokte">Saloni za nokte</a></li><li><a href="/za-barbere">Barberi i brijačnice</a></li><li><a href="/za-masazu">Masaža i wellness</a></li><li><a href="/za-osobne-trenere">Osobni treneri, joga i pilates</a></li><li><a href="/za-groomere">Grooming saloni</a></li><li><a href="/za-vulkanizere">Vulkanizeri</a></li></ul>
  </div>
</section>
<section class="tight">
  <div class="wrap">
    <div class="final">
      <h2>Prebaci teku u mobitel<span class="dot">.</span></h2>
      <p>Prvih 30 dana besplatno, ne treba ti bankovna kartica. Postavljanje traje nekoliko minuta, a ako želiš, postavimo ga zajedno.</p>
      <div class="cta cta-center"><a class="btn btn-primary" href="{{APP}}"><span class="plus" aria-hidden="true">+</span>Isprobaj 30 dana besplatno</a></div>
    </div>
  </div>
</section>
</main>
<footer>
  <div class="wrap">
    <div><strong>Bukoteka</strong> je proizvod tvrtke Velora.</div>
    <div><a href="/objave/">Objave</a> · <a href="/privatnost">Zaštita privatnosti</a> · <a href="/uvjeti">Uvjeti korištenja</a> · <a href="/podrska">Podrška</a> · Stranica ne koristi kolačiće.</div>
  </div>
</footer>
</body>
</html>
"""


def app(campaign):
    return f"https://app.bukoteka.hr/?utm_source=web&amp;utm_medium=objava&amp;utm_campaign={campaign}"


def post_page(p):
    url = f"https://bukoteka.hr/objave/{p['slug']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": p['naslov'], "description": p['opis'], "datePublished": p['datum'],
         "inLanguage": "hr", "url": url, "image": "https://bukoteka.hr/og-image.png",
         "author": {"@type": "Organization", "name": "Bukoteka"}, "publisher": {"@id": "https://bukoteka.hr/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bukoteka", "item": "https://bukoteka.hr/"},
            {"@type": "ListItem", "position": 2, "name": "Objave", "item": "https://bukoteka.hr/objave/"},
            {"@type": "ListItem", "position": 3, "name": p['naslov'], "item": url}]}]}
    body = f"""<section class="lp-hero teka-head">
  <div class="wrap" style="max-width:792px">
    <p class="crumbs"><a href="/">Bukoteka</a> › <a href="/objave/">Objave</a></p>
    <h1>{html.escape(p['naslov'])}</h1>
    <p class="meta">{hrdate(p['d'])} · {html.escape(p.get('oznaka', ''))}</p>
  </div>
</section>
<section class="tight">
  <div class="wrap">
    <article class="teka">
{md(p['body'])}
    </article>
  </div>
</section>"""
    return shell(f"{p['naslov']} · Bukoteka", p['opis'], url, body, ld).replace('{APP}', app(p['slug']))


def index_page(posts):
    url = "https://bukoteka.hr/objave/"
    items = ''.join(f'<li><a href="/objave/{p["slug"]}"><b>{html.escape(p["naslov"])}</b><span>{hrdate(p["d"])} · {html.escape(p["opis"])}</span></a></li>' for p in posts)
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Bukoteka — Objave", "url": url, "inLanguage": "hr",
          "publisher": {"@id": "https://bukoteka.hr/#organization"}}
    body = f"""<section class="lp-hero teka-head">
  <div class="wrap" style="max-width:792px">
    <p class="crumbs"><a href="/">Bukoteka</a> › Objave</p>
    <h1>Iz teke<span class="dot">.</span></h1>
    <p class="meta">Kratki savjeti za salone, obrte i sve koji rade po terminima: raspored, klijenti, online rezervacije i godina unaprijed.</p>
    <ul class="ob-list">{items}</ul>
  </div>
</section>"""
    return shell("Objave: savjeti za salone i obrte koji rade po terminima · Bukoteka",
                 "Kratki savjeti za frizere, kozmetičare, barbere, masažu, groomere, vulkanizere, trenere i sve koji rade po terminima.",
                 url, body, ld, 'website').replace('{APP}', app('objave'))


def sitemap(posts):
    sm = ROOT / 'sitemap.xml'
    lines = [l for l in sm.read_text(encoding='utf-8').split('\n') if '/objave/' not in l]
    add = ['  <url><loc>https://bukoteka.hr/objave/</loc><lastmod>%s</lastmod></url>' % posts[0]['datum']] if posts else []
    add += [f"  <url><loc>https://bukoteka.hr/objave/{p['slug']}</loc><lastmod>{p['datum']}</lastmod></url>" for p in posts]
    i = lines.index('</urlset>')
    sm.write_text('\n'.join(lines[:i] + add + lines[i:]), encoding='utf-8')


posts = load()
for p in posts:
    (OUT / f"{p['slug']}.html").write_text(post_page(p), encoding='utf-8')
    print('ok', p['slug'], len(p['opis']))
(OUT / 'index.html').write_text(index_page(posts), encoding='utf-8')
sitemap(posts)
print('objava:', len(posts))
