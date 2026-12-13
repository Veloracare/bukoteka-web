#!/usr/bin/env python3
"""Iz index.html (HR + EN) slaže početne stranice na drugim jezicima: sl/, sr/, bs/, cg/ (7. 12. 2026.).
Upotreba (iz korijena weba): python3 -I alati/jezici/prevedi.py
- hrvatski tekst (blokovi .hr, naslov, opis, alt …) zamjenjuje prijevodom iz prijevodi.py; engleski (.en) ostaje za prekidač EN
- relativne putanje (img/, video/, fonts/ …) postaju apsolutne (/img/ …), jer je stranica u podmapi
- canonical, og:url, lang, hreflang, poveznice App Storea po zemlji, poruke obrasca i jezik upita
- ponovno pokretanje nakon svake izmjene index.html; nedostajući prijevod = greška
Srpski: ekavica iz crnogorskog (ekav.py) + SR_RAZLIKE."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H))
sys.path.insert(0, H)
from izvuci import segments
import prijevodi as P
import naslovnica_prijevodi as N
import json
from ekav import ek

JEZICI = {  # mapa: (lang, oznaka, naziv, trgovina, locale)
    'sl': ('sl', 'SL', 'Slovenščina', 'si', 'sl_SI'),
    'sr': ('sr-Latn', 'SR', 'Srpski', 'rs', 'sr_RS'),
    'bs': ('bs', 'BS', 'Bosanski', 'ba', 'bs_BA'),
    'cg': ('cnr', 'CG', 'Crnogorski', 'me', 'sr_ME'),
}
Z = [(r'\bpodijeli', 'podeli'), (r'\bdijeli', 'deli'), (r'\bcijen', 'cen'), (r'\bCijen', 'Cen'), (r'podsjetnik', 'podsetnik'), (r'\bmobitel', 'telefon'), (r'\bMobitel', 'Telefon'),
     (r'\bjavit ćemo', 'javićemo'), (r'\bodgovorit ćemo', 'odgovorićemo'), (r'\bprenijeti', 'preneti'), (r'\bzamijeniti', 'zameniti'), (r'\bvrijeme', 'vreme'), (r'\bvremena', 'vremena'),
     (r'\bsvijet', 'svet'), (r'\bdvije\b', 'dve'), (r'\bnjegov', 'njegov'), (r'\bvlastitu', 'sopstvenu'), (r'\bmjest', 'mest'), (r'\bmjeseč', 'meseč'), (r'\bmjesec', 'mesec'), (r'\bsedmice', 'nedelje'),
     (r'\bsedmica', 'nedelja'), (r'ahtjev', 'ahtev'), (r'\b([Kk])lijentic', r'\1lijentkinj')]
def ekz(t):
    t = ek(t)
    for a_, b_ in Z: t = re.sub(a_, b_, t)
    return t

def rjecnik(k):
    if k == 'sl': return {**P.SL, **N.SL}
    if k == 'bs': return {**P.BS, **N.BS}
    cg = {**P.BS, **N.BS, **P.CG_RAZLIKE, **N.CG_RAZLIKE}
    if k == 'cg': return cg
    sr = {h: ekz(t) for h, t in cg.items()}
    for h, t in {**P.SR_RAZLIKE, **N.SR_RAZLIKE}.items(): sr[h] = t
    return sr

JS = {  # poruke obrasca u skripti (hr → jezik)
    'sl': {'Molimo ispuni sva polja.': 'Prosimo, izpolni vsa polja.', 'Označi privolu kako bismo ti se mogli javiti.': 'Označi privolitev, da se ti lahko oglasimo.', 'Pošalji upit e-mailom': 'Pošlji povpraševanje po e-pošti', 'Slanje nije uspjelo.': 'Pošiljanje ni uspelo.', 'Slanje nije uspjelo. Provjeri vezu.': 'Pošiljanje ni uspelo. Preveri povezavo.'},
    'bs': {'Molimo ispuni sva polja.': 'Molimo popuni sva polja.', 'Označi privolu kako bismo ti se mogli javiti.': 'Označi saglasnost kako bismo ti se mogli javiti.', 'Pošalji upit e-mailom': 'Pošalji upit e-mailom', 'Slanje nije uspjelo.': 'Slanje nije uspjelo.', 'Slanje nije uspjelo. Provjeri vezu.': 'Slanje nije uspjelo. Provjeri vezu.'},
}
JS['cg'] = JS['bs']; JS['sr'] = {k: v.replace('Provjeri', 'Proveri') for k, v in JS['bs'].items()}
OPCIJE = {  # djelatnosti u obrascu (hr / en → jezik / en)
    'sl': ['— izberi / choose —', 'Frizerski salon / Hair salon', 'Kozmetični salon / Beauty salon', 'Salon za nohte / Nail studio', 'Brivnica / Barber', 'Masaža / Massage', 'Drugo / Other'],
    'bs': ['— izaberi / choose —', 'Frizerski salon / Hair salon', 'Kozmetički salon / Beauty salon', 'Salon za nokte / Nail studio', 'Berbernica / Barber', 'Masaža / Massage', 'Drugo / Other'],
}
OPCIJE['cg'] = OPCIJE['sr'] = OPCIJE['bs']
HR_OPCIJE = ['— odaberi / choose —', 'Frizerski salon / Hair salon', 'Kozmetički salon / Beauty salon', 'Salon za nokte / Nail studio', 'Brijačnica / Barber', 'Masaža / Massage', 'Drugo / Other']

OSTALO = {  # tekst izvan blokova .hr (maketa rasporeda, djelatnosti): doslovne zamjene
    'sl': [('<span>pon<b>', '<span>pon<b>'), ('<span>uto<b>', '<span>tor<b>'), ('class="sel">sri<b>', 'class="sel">sre<b>'), ('<span>čet<b>', '<span>čet<b>'),
           ('>Frizeri</a>', '>Frizerji</a>'), ('>Kozmetičari</a>', '>Kozmetičarke</a>'), ('>Saloni za nokte</a>', '>Saloni za nohte</a>'), ('>Barberi i brijačnice</a>', '>Brivnice in barberji</a>'), ('>Vulkanizeri</a>', '>Vulkanizerji</a>'), ('>Grooming saloni</a>', '>Pasji saloni</a>'),
           ('>Masaža i wellness</a>', '>Masaže in wellness</a>'), ('>Osobni treneri, joga i pilates</a>', '>Osebni trenerji, joga in pilates</a>')],
    'bs': [('class="sel">sri<b>', 'class="sel">sri<b>'), ('>Barberi i brijačnice</a>', '>Berbernice</a>'), ('>Osobni treneri, joga i pilates</a>', '>Lični treneri, joga i pilates</a>')],
}
OSTALO['cg'] = OSTALO['bs']
OSTALO['sr'] = [('class="sel">sri<b>', 'class="sel">sre<b>'), ('>Barberi i brijačnice</a>', '>Berbernice</a>'), ('>Osobni treneri, joga i pilates</a>', '>Lični treneri, joga i pilates</a>')]
OSTALO = {k: [] for k in OSTALO}  # naslovnica D (13. 12. 2026.): toga više nema u HTML-u

FISK_PREDMET = {'sl': 'Zanima%20me%20izdajanje%20ra%C4%8Dunov%20v%20Bukoteki', 'sr': 'Zanima%20me%20fiskalizacija%20u%20Bukoteci', 'bs': 'Zanima%20me%20fiskalizacija%20u%20Bukoteci', 'cg': 'Zanima%20me%20fiskalizacija%20u%20Bukoteci'}

# Ivan 7. 12. 2026. („Preseli na .com”): SL, SR, BS i CG su na bukoteka.com/<jezik>/ (Worker ih dohvaća s ovog repozitorija),
# hrvatski ostaje na bukoteka.hr. Gumbi „Isprobaj” za SR, BS i CG vode na app.bukoteka.com (D-77).
COM = 'https://bukoteka.com'
APP_COM = ('sr', 'bs', 'cg')

# D-76 (Ivan 7. 12. 2026.: „Da, 6 € i 10 €”): saloni iz Srbije, BiH i Crne Gore plaćaju 6 €/60 € i 10 €/100 € (HR i SI 9/90 i 15/150 €).
CIJENE_REGIJA = [('data-m="9" data-g="90">9<', 'data-m="6" data-g="60">6<'), ('data-m="15" data-g="150">15<', 'data-m="10" data-g="100">10<'), ('<p class="kc"><b>15</b>', '<p class="kc"><b>10</b>'), (r'\b9 €', '6 €'), (r'\b90 €', '60 €'), (r'\b15 €', '10 €'), (r'\b150 €', '100 €'), ('€90\\b', '€60'), ('€150\\b', '€100'),
                 (r'"price": ?"9\.00"', lambda m: m.group(0).replace('9.00', '6.00')), (r'"price": ?"15\.00"', lambda m: m.group(0).replace('15.00', '10.00'))]
def regionalne_cijene(s):
    for a_, b_ in CIJENE_REGIJA: s = re.sub(a_, b_, s)
    return s

def jezicni_izbornik(trenutni):
    stavke = [('hr', 'https://bukoteka.hr/', 'HR', 'Hrvatski')] + [(k, f'{COM}/{k}/', v[1], v[2]) for k, v in JEZICI.items()]
    cur = ' aria-current="page"'
    li = ''.join(f'<li><a href="{u}" hreflang="{"hr" if k == "hr" else JEZICI[k][0]}"{cur if k == trenutni else ""}>{n} · {o}</a></li>' for k, u, o, n in stavke)
    return li

def hreflang():
    out = ['<link rel="alternate" hreflang="hr" href="https://bukoteka.hr/">']
    out += [f'<link rel="alternate" hreflang="{v[0]}" href="{COM}/{k}/">' for k, v in JEZICI.items()]
    out += ['<link rel="alternate" hreflang="x-default" href="https://bukoteka.hr/">']
    return '\n'.join(out)

def složi(src, k):
    lang, oznaka, naziv, trg, loc = JEZICI[k]; D = rjecnik(k); nedostaje = []
    # Objave postoje samo na hrvatskom: poveznica u podnožju ostaje samo na bukoteka.hr (12. 12. 2026.)
    src, n = re.subn(r' · <a href="/objave/">.*?</a>', '', src); assert n == 1, (k, 'poveznica Objave', n)
    segs = segments(src); s = src
    for a, b, t, vrsta in sorted(segs, key=lambda x: -x[0]):
        if t in ('Switch to English', 'Jezik / Language'): continue
        if t not in D: nedostaje.append(t); continue
        s = s[:a] + D[t] + s[b:]
    def jsl(m):
        h = json.loads(m.group(2))
        if h not in D: nedostaje.append(h); return m.group(0)
        return m.group(1) + json.dumps(D[h], ensure_ascii=False)
    s = re.sub(r'(\bLT?\()("(?:[^"\\]|\\.)*")', jsl, s)
    if nedostaje: sys.exit(f'{k}: nedostaje prijevod za:\n  ' + '\n  '.join(sorted(set(nedostaje))))
    jz = 'cnr' if k == 'cg' else k  # kod jezika u aplikaciji (?jezik=)
    s = s.replace('<html lang="hr" data-jezik="hr">', f'<html lang="{lang}" data-jezik="{jz}">', 1)
    s = s.replace('?jezik=hr"', f'?jezik={jz}"')
    s = s.replace('<link rel="canonical" href="https://bukoteka.hr/">', f'<link rel="canonical" href="{COM}/{k}/">', 1)
    s = re.sub(r'(<meta property="og:url" content=")https://bukoteka.hr/(")', rf'\1{COM}/{k}/\2', s)
    s = re.sub(r'(<meta property="og:locale" content=")[^"]*(")', rf'\1{loc}\2', s)
    # relativne putanje → apsolutne
    s = re.sub(r'\b(src|href|poster|srcset)="(?!https?:|#|/|mailto:|tel:|data:|sms:|whatsapp:)([^"]+)"', r'\1="/\2"', s)
    s = re.sub(r'url\((["\']?)(?!https?:|/|data:|#)([^)"\']+)\1\)', r'url(\1/\2\1)', s)
    s = s.replace('/privatnost?lang=en', '/privatnost?lang=en')
    # odredišne stranice djelatnosti na istom jeziku (alati/djelatnosti.py)
    s = re.sub(r'href="/(za-[a-z-]+)"', rf'href="/{k}/\1"', s)
    if k in APP_COM: s = re.sub(r'https://app\.bukoteka\.hr(?!/api/)', 'https://app.bukoteka.com', s)
    # jezici su na bukoteka.com; skripte i primjeri salona ostaju na bukoteka.hr (Worker na .com ne poslužuje /js ni /primjeri)
    s = s.replace('src="/js/', 'src="https://bukoteka.hr/js/').replace('href="/primjeri/', 'href="https://bukoteka.hr/primjeri/')
    # App Store po zemlji
    s = s.replace('https://apps.apple.com/hr/app/', f'https://apps.apple.com/{trg}/app/')
    # JS: jezik stranice, poruke, prekidač EN vraća na jezik stranice
    for h, t in JS[k].items(): s = s.replace("'" + h + "'", "'" + t + "'")
    s = s.replace("h.lang=en?'en':'hr';", f"h.lang=en?'en':'{lang}';")
    s = s.replace("b.textContent=en?'HR':'EN';", f"b.textContent=en?'{oznaka}':'EN';")
    s = s.replace("'Prebaci na hrvatski'", f"'{naziv}'")
    s = s.replace("lang:en?'en':'hr'", f"lang:en?'en':'{k}'")
    h = 'subject=Zanima%20me%20fiskalizacija%20u%20Bukoteci'; assert h in s, (k, h)
    s = s.replace(h, 'subject=' + FISK_PREDMET[k])
    for h, t in OSTALO[k]:
        assert h in s, (k, h); s = s.replace(h, t, 1)
    for h, t in zip(HR_OPCIJE, OPCIJE[k]): s = s.replace(f'>{h}</option>', f'>{t}</option>', 1)
    if k in APP_COM: s = regionalne_cijene(s)
    if k == 'sl':  # nema slovenskih oznaka trgovina: engleske umjesto hrvatskih (9. 12. 2026.)
        s = s.replace('/img/app-store-hr.svg', '/img/app-store-en.svg').replace('/img/google-play-hr.png', '/img/google-play-en.png')
    s = s.replace('<!--JEZICI-->', jezicni_izbornik(k)).replace('>HR</summary>', f'>{oznaka}</summary>', 1)
    return s

if __name__ == '__main__':
    p = os.path.join(ROOT, 'index.html'); src = open(p, encoding='utf-8').read()
    src = re.sub(r'(<ul class="langs">).*?(</ul>)', r'\1<!--JEZICI-->\2', src, count=1, flags=re.S)
    src = re.sub(r'<!--HREFLANG-->.*?<!--/HREFLANG-->', '<!--HREFLANG-->\n' + hreflang().replace('\\', '\\\\') + '\n<!--/HREFLANG-->', src, count=1, flags=re.S)
    assert '<!--JEZICI-->' in src
    gotovo = {k: složi(src, k) for k in JEZICI}  # prvo sve složi, pa tek onda piši: greška ne smije isprazniti stranicu
    for k, html in gotovo.items():
        os.makedirs(os.path.join(ROOT, k), exist_ok=True)
        with open(os.path.join(ROOT, k, 'index.html'), 'w', encoding='utf-8') as f: f.write(html)
        print('napisano', k + '/index.html')
    open(p, 'w', encoding='utf-8').write(src.replace('<!--JEZICI-->', jezicni_izbornik('hr')))
    print('osvježen index.html (izbornik jezika, hreflang)')
