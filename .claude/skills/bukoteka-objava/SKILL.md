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
   Tema mora odgovarati na stvarno pitanje vlasnika salona, ne opisivati Bukoteku.

## Popis tema (redom)
- Kako smanjiti „nedolaske” bez SMS podsjetnika (poruka dan prije, pravila otkazivanja, kapara izvan aplikacije) — pošteno navesti da Bukoteka ne šalje SMS.
- Kako postaviti Google profil tvrtke za salon (korak po korak) i gdje staviti poveznicu za rezervacije.
- Koliko traju usluge: primjeri trajanja za frizere, nokte, kozmetiku (iz predložaka u aplikaciji, vidi alati/djelatnosti.py).
- Kako organizirati raspored kad u salonu radi više osoba.
- Pravila otkazivanja termina: primjeri teksta za salon.
- Rokovnik vs. aplikacija za barbere / za kozmetičarke (inačica objave „teka ili aplikacija” po djelatnosti).
- Godišnji odmor salona: kako ga najaviti klijentima.
- Prvi tjedan s aplikacijom: kako prebaciti termine iz teke.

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
Commitaj na radnu granu, otvori pull request s naslovom „Objava: <naslov>” i kratkim sažetkom; Ivan spaja jednim klikom.
