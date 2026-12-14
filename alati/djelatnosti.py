"""Odredišne stranice po djelatnosti (SEO, 24. 11. 2026.).

Stil i podnožje preuzimaju se iz index.html (isti <style>), pa stranice prate dizajn naslovnice.
Usluge i trajanja = predlošci iz aplikacije (~/code/termino/web/app.js, `presets`), boja = TEMA_PO_DJELATNOSTI.
Tvrdnje samo o onome što aplikacija radi (vidi FAQ na naslovnici). Pokretanje iz korijena repoa:
    python3 -I alati/djelatnosti.py
"""
import html, json, re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "jezici"))

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = (ROOT / 'index.html').read_text(encoding='utf-8')
STYLE = re.search(r'<style>.*?</style>', (ROOT / 'alati' / 'djelatnosti_stil_d.html').read_text(encoding='utf-8'), re.S).group(0)  # dizajn naslovnice D (13. 12. 2026.)

EXTRA_STARO = """<style>
.lp-hero{padding:56px 0 24px}
.lp-hero .lead{font-size:clamp(18px,2.4vw,21px);color:var(--muted);max-width:640px;margin:0 0 26px}
.lp-grid{display:grid;gap:28px;align-items:start}
@media(min-width:860px){.lp-grid{grid-template-columns:1.1fr .9fr}}
.lp-list{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.lp-list li{background:var(--paper);border-radius:18px;padding:14px 18px;box-shadow:var(--sh1);display:flex;justify-content:space-between;gap:12px}
.lp-list li span{color:var(--muted);white-space:nowrap}
.lp-shot{max-width:320px;margin:0 auto}
.lp-shot img{width:100%;height:auto;border-radius:28px;box-shadow:var(--sh2)}
.lp-points{display:grid;gap:14px;margin:0;padding:0;list-style:none}
.lp-points li{background:var(--paper);border-radius:20px;padding:18px 20px;box-shadow:var(--sh1)}
.lp-points b{display:block;margin-bottom:4px}
.lp-related{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.lp-related a{background:var(--paper);border-radius:999px;padding:8px 16px;box-shadow:var(--sh1);text-decoration:none;color:var(--ink);font-weight:500}
.crumbs{font-size:14px;color:var(--muted);margin:0 0 14px}.crumbs a{color:inherit}
</style>"""

PODSJETNIK = 'Da, jednim dodirom. Bukoteka pripremi poruku s datumom, vremenom i uslugom, a ti je pošalješ WhatsAppom ili SMS-om sa svog mobitela. Bukoteka sama ne šalje automatske poruke i ne naplaćuje ih.'
PAGES = [
  dict(slug='za-frizere', ime='Frizeri', title='Aplikacija za frizere: termini i online naručivanje · Bukoteka',
       desc='Bukoteka za frizerske salone: muško i žensko šišanje, feniranje i trajanja upisana unaprijed. Termin upisuješ dodirom, klijenti mogu i sami. 30 dana besplatno.',
       h1='Aplikacija za frizerski salon: <em>termini dodirom.</em>',
       lead='Klijentica nazove dok imaš boju u rukama? U Bukoteci dodirneš prazno mjesto, odabereš uslugu i klijenticu, i termin je upisan. Bilježnica može ostati u ladici.',
       usluge=[('Muško šišanje', 15), ('Žensko šišanje', 30), ('Feniranje', 20), ('Šišanje i feniranje', 50)], tema='koraljnu',
       shot=('03-brzi-upis', 'Brzi upis termina za frizerski salon u Bukoteci (testni podaci)'),
       tocke=[('Vrijeme na minutu', 'Termin u 9:07? Početak namjestiš točno kako ste se dogovorili, bez zaokruživanja na pola sata.'),
              ('Spremljeni klijenti', 'Ime i telefon upišeš jednom. Sljedeći put klijenticu samo odabereš s popisa.'),
              ('Više frizerki, jedan pregled', 'Svaka osoba ima svoje radno vrijeme i usluge, a ti vidiš cijeli salon na jednom mjestu.')],
       faq=[('Mogu li promijeniti usluge i trajanja?', 'Da. Predložene usluge su samo početak: dodaješ, brišeš i mijenjaš usluge i njihova trajanja kako radiš u svom salonu.'),
            ('Može li klijentica odabrati frizerku?', 'Uz Bukoteku Online klijentica na poveznici bira uslugu, vrijeme i osobu kod koje želi, ili „bilo tko slobodan”. Ti potvrdiš zahtjev.'),
            ('Mogu li klijentici poslati podsjetnik?', PODSJETNIK)],
       srodne=['za-barbere', 'za-masazu']),
  dict(slug='za-barbere', ime='Barberi i brijačnice', title='Aplikacija za barbere i brijačnice: raspored termina · Bukoteka',
       desc='Raspored termina za barber shop i brijačnicu: šišanje, brada ili oboje, svaki brijač sa svojim rasporedom. Klijenti biraju termin preko poveznice. 30 dana besplatno.',
       h1='Termini za barber shop, <em>bez poruka tamo-amo.</em>',
       lead='Petak u pet je svima omiljen termin. U Bukoteci cijeli dan vidiš na jednom ekranu, a klijent preko tvoje poveznice sam vidi tko je kad slobodan.',
       usluge=[('Šišanje', 30), ('Uređivanje brade', 20), ('Šišanje i brada', 45)], tema='čelično plavu',
       shot=('teka-barberi', 'Dnevna satnica brijačnice u Bukoteci (testni podaci)'),
       tocke=[('Svaki brijač svoj raspored', 'Radno vrijeme, odmori i usluge za svaku osobu posebno. Klijent bira kod koga želi.'),
              ('Upis dok šišaš', 'Dodirneš prazno mjesto, odabereš uslugu i klijenta. Nekoliko dodira, bez tipkanja.'),
              ('Poveznica za Instagram', 'Uz Bukoteku Online poveznicu za rezervacije staviš u profil, a ti samo potvrđuješ zahtjeve.')],
       faq=[('Mogu li ostaviti termine samo za stalne klijente?', 'Termine upisuješ i sam, a online rezervacije uključuješ samo ako želiš (Bukoteka Online). Svaki online zahtjev potvrđuješ ili odbiješ.'),
            ('Radi li na mobitelu?', 'Da. Bukoteka radi u pregledniku na mobitelu, tabletu i računalu, bez instalacije.'),
            ('Mogu li dodati drugog brijača kasnije?', 'Da. Osobu dodaš kad god želiš, pošalješ joj poveznicu za prijavu i možeš joj ukinuti pristup kad želiš.')],
       srodne=['za-frizere', 'za-osobne-trenere']),
  dict(slug='za-vulkanizere', ime='Vulkanizeri', title='Naručivanje za vulkanizere: termini za zamjenu guma · Bukoteka',
       desc='Termini za zamjenu i balansiranje guma po satnici, bez dvostrukih upisa u sezoni. Klijent šalje zahtjev preko poveznice, ti potvrdiš. 30 dana besplatno.',
       h1='Termini za zamjenu guma, <em>bez gužve u sezoni.</em>',
       lead='Zimske gume, a svi su zvali za deset sati? U Bukoteci svaki termin ima svoje mjesto i trajanje, pa se dva auta ne upišu u isto vrijeme.',
       usluge=[('Zamjena guma', 30), ('Balansiranje kotača', 30)], tema='čelično plavu',
       shot=('teka-vulkanizeri', 'Raspored dana za vulkanizersku radionicu u Bukoteci (testni podaci)'),
       tocke=[('Cijeli dan na jednom ekranu', 'Vidiš što je sljedeće i gdje ima mjesta, i na mobitelu u radionici i na računalu.'),
              ('Zahtjevi preko poveznice', 'Uz Bukoteku Online klijent pošalje zahtjev za termin. Dok zahtjev čeka tvoju potvrdu, to vrijeme nitko drugi ne može uzeti.'),
              ('Radno vrijeme i blagdani', 'Pauze i slobodni dani su u rasporedu, a hrvatski blagdani su već upisani.')],
       faq=[('Mogu li dodati i druge usluge, npr. skladištenje guma?', 'Da. Usluge i njihova trajanja upisuješ sam, predlošci su samo početak.'),
            ('Moraju li klijenti otvoriti račun?', 'Ne. Klijent otvori tvoju poveznicu, odabere uslugu i vrijeme te upiše ime i telefon.'),
            ('Imam dva radnika. Može li svaki imati svoj raspored?', 'Da. Svakoj osobi upišeš radno vrijeme i usluge, a svaki termin vežeš uz osobu koja ga radi.')],
       srodne=['za-groomere', 'za-osobne-trenere']),
  dict(slug='za-groomere', ime='Grooming saloni', title='Aplikacija za groomere: termini za šišanje pasa · Bukoteka',
       desc='Bukoteka za grooming salone: šišanje malog i velikog psa s pravim trajanjem, dnevni odmor i slobodni dani u rasporedu. Rezervacije i preko poveznice.',
       h1='Grooming salon: <em>termini za male i velike pse.</em>',
       lead='Vlasnik nazove, a ti upravo kupaš psa? Bukoteka pamti tko dolazi i koliko traje, a uz Bukoteku Online vlasnik pošalje zahtjev i kad ne možeš na telefon.',
       usluge=[('Šišanje malog psa', 60), ('Šišanje velikog psa', 90)], tema='jantarnu',
       shot=('11-javna-stranica-usluge', 'Javna stranica za rezervacije s odabirom usluge (testni podaci)'),
       tocke=[('Pravo trajanje za svakog psa', 'Mali i veliki pas nisu isti posao. Svaka usluga ima svoje trajanje, pa se termini ne preklapaju.'),
              ('Pauza ostaje pauza', 'Dnevni odmor i slobodni dani su u rasporedu, pa nitko ne upiše termin u vrijeme pauze.'),
              ('Vlasnici na jednom mjestu', 'Ime i telefon upišeš jednom, sljedeći put vlasnika samo odabereš.')],
       faq=[('Mogu li dodati kupanje ili rezanje noktiju?', 'Da. Usluge i trajanja upisuješ sam, predlošci su samo početak.'),
            ('Kako vlasnik rezervira termin?', 'Uz Bukoteku Online vlasnik otvori tvoju poveznicu, odabere uslugu i vrijeme. Ti potvrdiš ili odbiješ zahtjev.'),
            ('Mogu li vlasniku ljubimca poslati podsjetnik?', PODSJETNIK)],
       srodne=['za-vulkanizere', 'za-masazu']),
  dict(slug='za-masazu', ime='Masaža i wellness', title='Raspored termina za masažu i wellness · Bukoteka',
       desc='Raspored za masažu, wellness i spa: masaža leđa ili tijela s trajanjem koje postaviš, klijent bira terapeuta ili bilo tko slobodan. 30 dana besplatno.',
       h1='Termini za masažu i wellness, <em>bez dvostrukih upisa.</em>',
       lead='Dok masiraš, ne možeš na telefon. Uz Bukoteku Online klijent preko poveznice pošalje zahtjev za termin, a ti ga potvrdiš kad stigneš.',
       usluge=[('Masaža leđa', 30), ('Masaža tijela', 60), ('Spa tretman', 60), ('Sauna', 45)], tema='zelenu (kadulja)',
       shot=('12-javna-stranica-termini', 'Potvrda online rezervacije na stranici salona (testni podaci)'),
       tocke=[('Klijent bira kod koga', 'Ako vas radi više, klijent bira osobu ili „bilo tko slobodan”.'),
              ('Odmor između tretmana', 'Radno vrijeme, dnevni odmor i slobodne dane postaviš za svaku osobu.'),
              ('Na mobitelu i računalu', 'Bukoteka radi u pregledniku, bez instalacije.')],
       faq=[('Mogu li odbiti online zahtjev?', 'Da. Svaki zahtjev potvrdiš ili odbiješ. Dok čeka odluku, to vrijeme nitko drugi ne može uzeti.'),
            ('Mogu li sakriti neke usluge od online rezervacija?', 'Ograničenje „osoba ne radi uslugu” vrijedi za online rezervacije, pa klijent vidi samo ono što ta osoba radi.'),
            ('Koliko košta?', 'Bukoteka 9 € mjesečno, Bukoteka Online (s rezervacijama) 15 € mjesečno. Prvih 30 dana je besplatno, bez kartice.')],
       srodne=['za-frizere', 'za-osobne-trenere']),
  dict(slug='za-osobne-trenere', ime='Osobni treneri, joga i pilates', title='Termini za osobne trenere, jogu i pilates · Bukoteka',
       desc='Raspored treninga i individualnih satova: trajanje postaviš sam, klijent bira slobodan termin preko poveznice, a ti potvrdiš. 30 dana besplatno, bez kartice.',
       h1='Treninzi po terminima: <em>klijenti biraju slobodan sat.</em>',
       lead='Individualni treninzi, konzultacije, uvodni sat joge ili pilatesa. U Bukoteci postaviš usluge i trajanja, a klijenti vide samo ono što je stvarno slobodno.',
       usluge=[('Individualni trening', 60), ('Konzultacije', 30), ('Individualni sat (joga, pilates)', 60), ('Uvodni sat', 45)], tema='zelenu (kadulja)',
       shot=('06-spremljeni-klijenti', 'Popis spremljenih klijenata u Bukoteci (testni podaci)'),
       tocke=[('Tvoj tjedan na dlanu', 'Dva tjedna rasporeda na jednom ekranu, s odmorima i slobodnim danima.'),
              ('Stalni klijenti', 'Klijente spremiš jednom. Na podržanim mobitelima možeš ih odabrati iz imenika ili uvesti .vcf datoteku.'),
              ('Poveznica u bio', 'Uz Bukoteku Online poveznicu staviš na Instagram ili Google profil, a zahtjeve potvrđuješ ti.')],
       faq=[('Mogu li voditi grupne treninge?', 'Bukoteka je napravljena za termine s jednim klijentom. Grupne satove s više prijava na isti termin zasad ne podržava.'),
            ('Radi li i za instrukcije ili fotografe?', 'Da. Ako radiš po terminima, postaviš svoje usluge i trajanja. Predlošci postoje i za instrukcije, fotografiju i savjetovanje.'),
            ('Što nakon 30 dana probe?', 'Ništa se ne naplaćuje automatski. Podatke možeš pregledati i izvesti, a za nove upise biraš pretplatu.')],
       srodne=['za-masazu', 'za-barbere']),
  # kozmetičari i nokti (9. 12. 2026.): bez boje teme u rečenici „Kako počinješ” (tema=None)
  dict(slug='za-kozmeticare', ime='Kozmetičari', title='Aplikacija za kozmetički salon: termini i online naručivanje · Bukoteka',
       desc='Bukoteka za kozmetičke salone: njega lica, depilacija i obrve s trajanjima upisanima unaprijed. Termin upisuješ dodirom, klijentice mogu i same. 30 dana besplatno.',
       h1='Aplikacija za kozmetički salon: <em>termini dodirom.</em>',
       lead='Klijentica piše dok radiš tretman? U Bukoteci dodirneš prazno mjesto, odabereš uslugu i klijenticu, i termin je upisan. Bez bilježnice i bez traženja po porukama.',
       usluge=[('Njega lica', 60), ('Depilacija', 30), ('Obrve', 15)], tema=None,
       shot=('teka-kozmeticari', 'Dan kozmetičkog salona u Bukoteci (testni podaci)'),
       tocke=[('Tretmani različitih trajanja', 'Njega lica traje sat, obrve petnaest minuta. Svaka usluga ima svoje trajanje, pa se termini ne preklapaju.'),
              ('Spremljene klijentice', 'Ime i telefon upišeš jednom. Sljedeći put klijenticu samo odabereš s popisa.'),
              ('Podsjetnik jednim dodirom', 'Poruku s terminom pošalješ WhatsAppom ili SMS-om sa svog broja, bez naplate po poruci.')],
       faq=[('Mogu li promijeniti usluge i trajanja?', 'Da. Predložene usluge su samo početak: dodaješ, brišeš i mijenjaš usluge i trajanja kako radiš. Cjenik možeš i uslikati, pa se usluge upišu same.'),
            ('Mogu li klijentice rezervirati same?', 'Uz Bukoteku Online klijentica na poveznici bira tretman i slobodno vrijeme, bez računa. Ti potvrdiš zahtjev.'),
            ('Mogu li klijentici poslati podsjetnik?', PODSJETNIK)],
       srodne=['za-nokte', 'za-masazu']),
  dict(slug='za-nokte', ime='Saloni za nokte', title='Aplikacija za salon za nokte: termini i online naručivanje · Bukoteka',
       desc='Bukoteka za salone za nokte: manikura, trajni lak i pedikura s trajanjima upisanima unaprijed. Termin upisuješ dodirom, klijentice mogu i same. 30 dana besplatno.',
       h1='Aplikacija za salon za nokte: <em>termini dodirom.</em>',
       lead='Lak se suši, a klijentica pita za sljedeći termin? U Bukoteci dodirneš prazno mjesto, odabereš uslugu i klijenticu, i termin je upisan. Bez traženja olovke.',
       usluge=[('Manikura', 45), ('Trajni lak', 60), ('Pedikura', 60)], tema=None,
       shot=('teka-nokti', 'Dan salona za nokte u Bukoteci (testni podaci)'),
       tocke=[('Ponavljajući termini', 'Klijentica dolazi svaka tri tjedna? Termin upišeš jednom i ponoviš ga, pa mjesto ostaje njezino.'),
              ('Spremljene klijentice', 'Ime i telefon upišeš jednom. Sljedeći put klijenticu samo odabereš s popisa.'),
              ('Podsjetnik jednim dodirom', 'Poruku s terminom pošalješ WhatsAppom ili SMS-om sa svog broja, bez naplate po poruci.')],
       faq=[('Mogu li promijeniti usluge i trajanja?', 'Da. Predložene usluge su samo početak: dodaješ, brišeš i mijenjaš usluge i trajanja kako radiš. Cjenik možeš i uslikati, pa se usluge upišu same.'),
            ('Mogu li klijentice rezervirati same?', 'Uz Bukoteku Online klijentica na poveznici bira uslugu i slobodno vrijeme, bez računa. Ti potvrdiš zahtjev.'),
            ('Mogu li klijentici poslati podsjetnik?', PODSJETNIK)],
       srodne=['za-kozmeticare', 'za-frizere']),
]
NAZIV = {p['slug']: p['ime'] for p in PAGES}
ALL = [('za-frizere', 'frizeri'), ('za-barbere', 'barberi'), ('za-vulkanizere', 'vulkanizeri'), ('za-groomere', 'groomeri'), ('za-masazu', 'masaža'), ('za-osobne-trenere', 'treneri'), ('za-kozmeticare', 'kozmetičari'), ('za-nokte', 'nokti')]


JEZ = {'hr': ('hr', 'hr_HR', 'hr', ''), 'sl': ('sl', 'sl_SI', 'si', 'sl/'), 'sr': ('sr-Latn', 'sr_RS', 'rs', 'sr/'), 'bs': ('bs', 'bs_BA', 'ba', 'bs/'), 'cg': ('cnr', 'sr_ME', 'me', 'cg/')}
NEDOSTAJE = set()
DOM = {j: 'https://bukoteka.hr/' if j == 'hr' else 'https://bukoteka.com/' for j in JEZ}  # SL/SR/BS/CG su na .com (Ivan 7. 12. 2026.)
def rjecnik(k):
    if k == 'hr': return None
    import prevedi, djelatnosti_prijevodi as DP
    cg = {**DP.BS, **DP.CG_RAZLIKE}
    if k == 'sl': return DP.SL
    if k == 'bs': return DP.BS
    if k == 'cg': return cg
    d = {h: prevedi.ekz(t) for h, t in cg.items()}; d.update(DP.SR_RAZLIKE); return d

def page(p, k='hr'):
    D = rjecnik(k); lang, loc, trg, pre = JEZ[k]
    def T(t):
        if D is None: return t
        if t not in D: NEDOSTAJE.add(t); return t
        return D[t]
    dom = DOM[k]
    url = f"{dom}{pre}{p['slug']}"
    jz = 'cnr' if k == 'cg' else k
    app = f"https://app.bukoteka.{'com' if k in ('sr', 'bs', 'cg') else 'hr'}/?jezik={jz}&utm_source=web&utm_medium=odredisna&utm_campaign={p['slug']}" + (f"-{k}" if k != 'hr' else '')
    ime = T(p['ime'])
    alt = '\n'.join(f'<link rel="alternate" hreflang="{JEZ[j][0]}" href="{DOM[j]}{JEZ[j][3]}{p["slug"]}">' for j in JEZ) + f'\n<link rel="alternate" hreflang="x-default" href="https://bukoteka.hr/{p["slug"]}">'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bukoteka", "item": f"{dom}{pre}"},
            {"@type": "ListItem", "position": 2, "name": ime, "item": url}]},
        {"@type": "WebApplication", "name": "Bukoteka", "url": "https://app.bukoteka.hr/", "applicationCategory": "BusinessApplication",
         "operatingSystem": "Web", "inLanguage": lang, "publisher": {"@id": "https://bukoteka.hr/#organization"},
         "offers": [{"@type": "Offer", "name": "Bukoteka", "price": "9.00", "priceCurrency": "EUR"},
                    {"@type": "Offer", "name": "Bukoteka Online", "price": "15.00", "priceCurrency": "EUR"}]}]}
    e = html.escape
    usl = ''.join(f'<li>{e(T(n))}<span>{m} min</span></li>' for n, m in p['usluge'])
    toc = ''.join(f'<li><b>{e(T(a))}</b>{e(T(b))}</li>' for a, b in p['tocke'])
    faq = ''.join(f'<details><summary>{e(T(q))}</summary><p>{e(T(a))}</p></details>' for q, a in p['faq'])
    rel = ''.join(f'<a href="/{pre}{s}">{e(T("Bukoteka za: " + NAZIV[s].lower()))}</a>' for s in p['srodne']) + f'<a href="/{pre}">{e(T("Naslovnica"))}</a>'
    vrh = f"https://app.bukoteka.{'com' if k in ('sr', 'bs', 'cg') else 'hr'}/?jezik={jz}"
    sub = (f'{e(T("Kad odabereš djelatnost, Bukoteka predloži usluge i trajanja, a sučelje dobije"))} {e(T(p["tema"]))} {e(T("boju. Sve možeš promijeniti."))}'
           if p['tema'] else e(T("Kad odabereš djelatnost, Bukoteka predloži usluge i trajanja. Sve možeš promijeniti.")))
    js = '/js/' if k == 'hr' else 'https://bukoteka.hr/js/'  # .com ne poslužuje /js
    badge = 'hr' if k in ('hr', 'sr', 'bs', 'cg') else 'en'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(T(p['title']))}</title>
<meta name="description" content="{e(T(p['desc']))}">
<meta name="theme-color" content="#eca49d">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bukoteka">
<meta property="og:locale" content="{loc}">
<meta property="og:title" content="{e(T(p['title']))}">
<meta property="og:description" content="{e(T(p['desc']))}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://bukoteka.hr/og-image.png">
<meta name="twitter:card" content="summary_large_image">
{STYLE}
<link rel="preload" href="/fonts/gabarito-latin.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/{pre}" aria-label="Bukoteka"><img class="brandicon" src="/favicon.svg" width="34" height="34" alt=""><span>bukoteka</span></a>
    <div class="topnav"><a class="btn btn-accent btn-small" href="{vrh}">{e(T("Isprobaj besplatno"))}</a></div>
  </div>
</header>
<main>
<section class="lp-hero">
  <div class="wrap">
    <p class="crumbs"><a href="/{pre}">Bukoteka</a> › {e(ime)}</p>
    <h1>{T(p['h1'])}</h1>
    <p class="lead">{e(T(p['lead']))}</p>
    <div class="cta"><a class="btn btn-primary" href="{app}"><span class="plus" aria-hidden="true">+</span>{e(T("Isprobaj 30 dana besplatno"))}</a></div>
    <p class="note">{e(T("Bez kartice i bez automatske naplate. Radi u pregledniku na mobitelu i računalu, a aplikaciju možeš preuzeti i u trgovini."))}</p>
    <div class="stores">
      <a class="badge" href="https://apps.apple.com/{trg}/app/bukoteka-termini-za-salone/id6837406347" target="_blank" rel="noopener"><img src="/img/app-store-{badge}.svg?v=2" alt="{e(T('Preuzmi u App Storeu'))}"></a>
      <a class="badge gp" href="https://play.google.com/store/apps/details?id=hr.bukoteka.app" target="_blank" rel="noopener"><img src="/img/google-play-{badge}.png?v=2" alt="{e(T('Preuzmite na Google Playu'))}"></a>
    </div>
  </div>
</section>
<section class="tight">
  <div class="wrap lp-grid">
    <div>
      <p class="eyebrow">{e(T("Kako počinješ"))}</p>
      <h2>{e(T("Usluge su već predložene"))}<span class="dot">.</span></h2>
      <p class="sub">{sub}</p>
      <ul class="lp-list">{usl}</ul>
    </div>
    <figure class="lp-shot"><img src="/img/app/{p['shot'][0]}.jpg?v=4" width="560" height="1214" loading="lazy" alt="{e(T(p['shot'][1]))}"></figure>
  </div>
</section>
<section class="tight">
  <div class="wrap">
    <p class="eyebrow">{e(T("Zašto Bukoteka"))}</p>
    <h2>{e(T("Što dobiješ"))}<span class="dot">.</span></h2>
    <ul class="lp-points">{toc}</ul>
  </div>
</section>
<section class="tight cij">
  <div class="wrap">
    <p class="eyebrow">{e(T("Cijene"))}</p>
    <h2>{e(T("Dvije ponude"))}<span class="dot">.</span></h2>
    <ul class="lp-points">
      <li><b>{e(T("Bukoteka · 9 € mjesečno ili 90 € godišnje"))}</b>{e(T("Termine upisuješ ti: raspored, usluge, radno vrijeme, odmori, klijenti i brzi upis."))}</li>
      <li><b>{e(T("Bukoteka Online · 15 € mjesečno ili 150 € godišnje"))}</b>{e(T("Sve iz Bukoteke, uz poveznicu za rezervacije za Instagram, Facebook ili Google profil tvrtke. Zahtjeve potvrđuješ ti."))}</li>
    </ul>
    <p class="note">{e(T("Prvih 30 dana besplatno. Cijene su konačne (Velora nije u sustavu PDV-a)."))}</p>
  </div>
</section>
<section class="tight">
  <div class="wrap">
    <p class="eyebrow">{e(T("Česta pitanja"))}</p>
    <h2>{e(T("Pitanja i odgovori"))}<span class="dot">.</span></h2>
    <div class="faq">{faq}</div>
    <div class="lp-related">{rel}</div>
  </div>
</section>
<section class="tight">
  <div class="wrap">
    <div class="final">
      <h2>{e(T("Kreni danas"))}<span class="dot">.</span></h2>
      <p>{e(T("Prvih 30 dana besplatno, ne treba ti bankovna kartica. Postavljanje traje nekoliko minuta."))}</p>
      <div class="cta cta-center"><a class="btn btn-primary" href="{app}"><span class="plus" aria-hidden="true">+</span>{e(T("Isprobaj 30 dana besplatno"))}</a></div>
    </div>
  </div>
</section>
</main>
<footer>
  <div class="wrap">
    <div><strong>Bukoteka</strong> {e(T("je proizvod tvrtke Velora."))}</div>
    <div><a href="/privatnost">{e(T("Zaštita privatnosti"))}</a> · <a href="/uvjeti">{e(T("Uvjeti korištenja"))}</a> · <a href="/podrska">{e(T("Podrška"))}</a> · {e(T("Stranica ne koristi kolačiće."))}</div>
  </div>
</footer>
<script>/* D-65: oznake s letka, e-pošte ili koda partnera prenose se u poveznice na aplikaciju (bez kolačića). */(function(){{try{{var q=new URLSearchParams(location.search),p=[];['utm_source','utm_medium','utm_campaign','utm_content','ref','kod'].forEach(function(n){{var v=q.get(n);if(v)p.push([n,v])}});if(!p.length)return;var land=location.pathname.replace(/\.html$/,'').replace(/[^a-z0-9-]/gi,'').slice(0,40)||'naslovnica';document.querySelectorAll('a[href*="app.bukoteka."]').forEach(function(a){{if(a.href.indexOf('/api/')>-1)return;var u=new URL(a.href);p.forEach(function(x){{if(!u.searchParams.has(x[0]))u.searchParams.set(x[0],x[1])}});u.searchParams.set('utm_landing',land);a.href=u.toString()}})}}catch(e){{}}}})();</script>
<script src="{js}gsap.min.js"></script><script src="{js}ScrollTrigger.min.js"></script><script src="{js}lenis.min.js"></script>
<script>(function(){{if(!window.gsap||matchMedia('(prefers-reduced-motion: reduce)').matches)return;gsap.registerPlugin(ScrollTrigger);
var l=new Lenis({{lerp:.12}});l.on('scroll',ScrollTrigger.update);gsap.ticker.add(function(t){{l.raf(t*1000)}});gsap.ticker.lagSmoothing(0);
gsap.from('.lp-hero h1, .lp-hero .lead, .lp-hero .cta, .lp-hero .stores',{{y:40,autoAlpha:0,duration:.8,stagger:.08,ease:'power3.out'}});
gsap.from('.lp-hero h1 em',{{rotate:-8,scale:.8,duration:1,delay:.3,ease:'back.out(2)'}});
gsap.utils.toArray('section.tight h2, section.tight .eyebrow, .lp-shot, .final').forEach(function(e){{gsap.from(e,{{y:50,autoAlpha:0,duration:.8,ease:'power3.out',scrollTrigger:{{trigger:e,start:'top 88%'}}}})}});
gsap.utils.toArray('.lp-list, .lp-points, .faq').forEach(function(g){{gsap.from(g.children,{{y:30,autoAlpha:0,duration:.6,stagger:.08,ease:'power2.out',scrollTrigger:{{trigger:g,start:'top 85%'}}}})}});
gsap.to('.lp-shot img',{{yPercent:-6,ease:'none',scrollTrigger:{{trigger:'.lp-shot',scrub:true}}}});
}})();</script>
</body>
</html>
"""



if __name__ == '__main__':
    for k in JEZ:
        for p in PAGES:
            out = ROOT / JEZ[k][3] / f"{p['slug']}.html"; out.parent.mkdir(exist_ok=True)
            html_ = page(p, k)
            if k in ('sr', 'bs', 'cg'):  # D-76: 6/60 € i 10/100 €
                import prevedi; html_ = prevedi.regionalne_cijene(html_)
            out.write_text(html_, encoding='utf-8')
        print('ok', k)
    if NEDOSTAJE:
        open('/tmp/djel-nedostaje.txt', 'w').write('\n'.join(sorted(NEDOSTAJE))); sys.exit(f'NEDOSTAJE {len(NEDOSTAJE)}')
