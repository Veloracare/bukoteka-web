---
name: bukoteka-objava
description: Napiši i pripremi novu objavu (blog) za bukoteka.hr/objave u stilu teke, s provjerenim tvrdnjama, te kratke tekstove za Facebook koji vode na nju. Koristi kad treba nova objava na webu ili kad tjedni prodajni ciklus traži sadržaj.
---

# Nova objava na bukoteka.hr/objave

Cilj: jedna korisna objava tjedno koju vlasnik salona traži na Googleu, a koja ga vodi na probu.
Kvaliteta je važnija od broja: Google kažnjava masovni AI sadržaj. Najviše 1 objava tjedno.

## Prije pisanja
1. Pročitaj `.claude/skills/CINJENICE.md`. Tvrdnje o aplikaciji smiju biti samo odande.
2. Pogledaj postojeće objave u `objave/izvori/` da ne ponoviš temu.
3. Odaberi temu s popisa ispod (prva koja još nije napisana) ili onu koju je Ivan zadao.
   Tema mora odgovarati na stvarno pitanje vlasnika salona ili obrta, ne opisivati Bukoteku.
   Svaka objava ima barem jedan primjer izvan beauty djelatnosti ili je posvećena jednoj od njih.

## Popis tema (redom; djelatnosti se izmjenjuju, vidi CINJENICE.md „Djelatnosti”)
- Kako smanjiti „nedolaske”: poruka dan prije jednim dodirom (WhatsApp/SMS sa svog broja), pravila otkazivanja, lista čekanja. Pošteno: Bukoteka sama ne šalje automatske SMS-ove.
- Vulkanizeri: kako preživjeti sezonu zamjene guma bez gužve na telefonu (objaviti u veljači/ožujku i rujnu/listopadu).
- Kako postaviti Google profil tvrtke korak po korak i gdje staviti poveznicu na mini web stranicu i rezervacije.
- Osobni treneri: stalni klijenti i ponavljajući termini; siječanjski val novih klijenata.
- Koliko traju usluge: primjeri trajanja po djelatnosti (s odredišnih stranica / alati/djelatnosti.py).
- Grooming: mali i veliki pas, različita trajanja, vlasnici kao klijenti.
- Kako organizirati raspored kad radi više osoba (salon, wellness, barber shop).
- Masaža i wellness: odmor između tretmana, klijent bira osobu.
- Cjenik iz fotografije: kako prebaciti teku i cjenik u aplikaciju za 10 minuta.
- Pravila otkazivanja termina: primjeri teksta za različite djelatnosti.
- Godišnji odmor: kako ga najaviti klijentima.

## Pisanje
- Datoteka: `objave/izvori/GGGG-MM-DD-slug.md`, zaglavlje kao u postojećim objavama
  (naslov, opis do 155 znakova, datum = današnji datum, nikad unatrag; slug; oznaka).
- 500–900 riječi. Podnaslovi `## `, popisi `- `, **podebljano** štedljivo.
- Ton teke: „ti”, kratko, praktično, s poštovanjem prema bilježnici. Bez superlativa i izmišljenih brojki.
- Bukoteku spomeni tek u drugoj polovici i najviše 2–3 puta. Uvijek navedi i ono što ne radi ako je relevantno.
- Završi potpisom `— Bukoteka, raspored termina za salone i male obrte`.
- Ne kopiraj tuđe tekstove. Ako navodiš propis ili činjenicu izvan aplikacije, provjeri je na primarnom izvoru i stavi poveznicu.

## Izrada i provjera
1. `python3 alati/objave.py` (generira `objave/*.html`, popis i sitemap).
2. Otvori stranicu s Playwrightom (file://, mobitel 390 px) i pogledaj da se tekst ispravno prikazuje.
3. Pročitaj objavu još jednom samo radi tvrdnji: svaka tvrdnja o Bukoteci mora biti u CINJENICE.md.

## Facebook tekstovi
Uz svaku objavu napiši 2 kratke objave za Facebook stranicu Bukoteke (do 400 znakova, „ti”, jedno pitanje ili savjet, poveznica
`https://bukoteka.hr/objave/<slug>?utm_source=facebook&utm_medium=objava&utm_campaign=<slug>`, najviše 3 hashtaga).
Ako je Facebook stranica Bukoteke spojena u Buffer, spremi ih kao nacrte ili u red (pravila u bukoteka-prodaja-tjedan).
Ako nije, spremi ih u tjedni paket na Driveu.

## Objavljivanje
Web se objavljuje spajanjem u `main` (GitHub Pages). Nikad ne guraj izravno u `main`.
Commitaj na radnu granu i otvori pull request s naslovom „Objava: <naslov>” i kratkim sažetkom. Ako PR spada u trajno odobrenje za spajanje (CINJENICE.md, „Trajna odobrenja”) i provjere prolaze, spoji ga sam (`gh api -X PUT repos/Veloracare/bukoteka-web/pulls/<n>/merge -f merge_method=merge`) i javi Ivanu u tjednom paketu. Inače ga ostavi otvorenog za Ivana.
