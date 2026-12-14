---
name: bukoteka-outreach
description: Pripremi sljedeći val hladnih e-mailova salonima (samo d.o.o. i j.d.o.o.), podsjetnike i odgovore, uz evidenciju na Driveu. Koristi za nastavak outreacha Bukoteke ili kad tjedni ciklus traži novi val.
---

# Outreach Bukoteke (e-mail salonima)

## Zakonska pravila (odluka od 23. 11. 2026., ZEK čl. 50.) — ne kršiti
- Hladni e-mail SAMO pravnim osobama: d.o.o. ili j.d.o.o. Nikad obrtu (fizička osoba), nikad na osobnu adresu vlasnika.
- Adresa mora biti poslovna adresa iz javnog Sudskog registra (sudreg-data.gov.hr) ili s weba salona kao kontakt tvrtke.
- Jedna poruka i najviše jedan podsjetnik (4–7 radnih dana kasnije, u istoj niti). Nakon toga nikad više bez odgovora.
- Odgovor „odjava”, „ne”, prigovor ili bounce: odmah zabilježi u evidenciji i više se ne javljaj.
- WhatsApp, SMS i pozivi obrtnicima: NE. WhatsApp samo kao odgovor kad se netko sam javi.
- Podnožje svakog hladnog e-maila: izvor adrese, tko smo (Velora, obrt Ivana Brezca, Kapelica 1A, 52220 Kapelica, OIB iz evidencije na Driveu), odjava odgovorom „odjava”, poveznica bukoteka.hr/privatnost.

## Gdje su podaci (samo Drive, nikad u repozitorij)
- Evidencija i kandidati: Google Sheet „Bukoteka — Outreach evidencija i val 3 (2026-12-11)” (traži po naslovu).
- Izvori: „Bukoteka — Sudski registar pravne osobe (v3 …)”, „Bukoteka – baza salona v5 …”.
- Prethodni tekstovi: „Bukoteka – Val 1: nacrti e-mailova (24. 11. 2026.)”.

## Tjedni val
1. Gmail: pronađi sve odgovore na `bok@bukoteka.hr` od zadnjeg vala (i bounce od mailer-daemon). Upiši ih u evidenciju.
2. Na svaki stvarni odgovor odgovori u istoj niti (pošalji sam, prema trajnom odobrenju). Ako netko kaže „može”: ponudi termin za zajedničko postavljanje i poveznicu app.bukoteka.hr.
3. Podsjetnici: onima kojima je prva poruka poslana prije 4–7 radnih dana, bez odgovora i bez podsjetnika.
4. Novi val: najviše 15 novih adresa tjedno s popisa kandidata. Prije uvrštavanja provjeri pravni oblik u registru i da salon već nema online sustav (Fresha, Zoyya, Booksy, Terminica, SrediMe na webu ili Instagramu).
5. Tekst: personaliziraj prvu rečenicu (grad, djelatnost, nešto javno o salonu). Čisti tekst, bez slika i pixela, „Vi”.
   Poruka mora biti istinita prema `.claude/skills/CINJENICE.md`. Kut za val 3: „ne treba Vam web stranica: uz Bukoteku Online dobijete svoju stranicu salona s rezervacijama” + „postavim Vam salon za 10 minuta”.
   UTM: `?utm_source=email&utm_medium=outreach&utm_campaign=val<N>`.
6. Provjera pošiljatelja: napravi nacrte, pa `get_draft` na jednom. Ako `sender` nije bok@bukoteka.hr, STANI: ne šalji ništa i javi Ivanu (vidi CINJENICE.md, „POŠILJATELJ”).
   Tek ako je pošiljatelj bok@bukoteka.hr, pošalji nacrte (`send_message` s `draftId`; podsjetnik i odgovor kao nacrt u istoj niti). Prije slanja provjeri tekst: nema „google.com/url?q=”, ispravno ime i izvor u podnožju.
   Provjeri i POSLANU poruku (`get_message` RAW): od 14. 12. 2026. konektor prepisuje poveznice u google.com/url. Ako se to dogodi, stani nakon prve poruke i javi Ivanu (vidi CINJENICE.md).
7. Upiši sve poslano u evidenciju (datum, salon, e-mail, val, vrsta: prva/podsjetnik/odgovor, Gmail thread ID).

## Slanje
Ivan je 11. 12. 2026. dao trajno odobrenje za slanje (CINJENICE.md, „Trajna odobrenja”, Google). Šalji bez pitanja, ali samo ako su ispunjena sva pravila gore. Ako nešto nije sigurno (pravni oblik, izvor adrese), ne šalji i navedi to u tjednom paketu.

## Mjerenje
Broji odgovore i probe, ne otvaranja. Ako nakon 60 poslanih poruka nema nijedne probe, stani i predloži promjenu kanala ili poruke.
