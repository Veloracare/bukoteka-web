---
name: bukoteka-prodaja-tjedan
description: Tjedni prodajni ciklus Bukoteke: izvještaj, jedna objava na webu, Facebook objave, outreach val i jedan paket za Ivanovo odobrenje. Koristi u tjednom zakazanom zadatku ili kad Ivan traži „prodajni tjedan”.
---

# Tjedni prodajni ciklus Bukoteke

Ivan ima malo vremena. Cilj je da on tjedno potroši najviše 15 minuta: pročita jedan paket i odobri ga.
Ništa ne ide van (objava na webu, Facebook, e-mail) bez njegova odobrenja, osim trajnih odobrenja zapisanih u CINJENICE.md.

## Koraci (redom)
1. **Mjeri** (5 min rada):
   - Gmail: novi upiti s obrasca (bok@ / advisory@), odgovori na outreach, odjave, bounce.
   - Brevo: novi kontakti i statistika kampanja ako postoje (prvo `accounts_get_account`).
   - Buffer: statistika objava ako je Facebook stranica spojena.
   - Registracije i plaćeni korisnici: nemamo pristup bazi aplikacije. Pitaj Ivana za broj samo ako ga nije upisao u tjedni izvještaj na Driveu.
2. **Objava na webu:** skill `bukoteka-objava` (najviše 1 tjedno). Otvori pull request.
3. **Facebook:** 3 objave tjedno (pon, sri, pet u 19:30): 2 vezane uz novu objavu + 1 „iz teke” (savjet, anketa, humor iz salona, radionice ili teretane).
   Djelatnosti se izmjenjuju: u tjednu barem jedna objava za ne-beauty djelatnost (vulkanizeri, groomeri, treneri, masaža) s poveznicom na njezinu stranicu /za-…
   Prije zakazivanja pogledaj red u Bufferu (`list_posts`) da se tema ne ponovi.
   Preko Buffera samo ako je kanal Facebook stranice Bukoteke spojen (provjeri `list_channels`; NE koristi LinkedIn kanal Velora Advisory za Bukoteku).
   Trajno odobrenje (vidi CINJENICE.md): objave zakaži izravno (`customScheduled`, pon/sri/pet 19:30 Europe/Zagreb), samo na Facebook stranicu Bukoteka, samo s tvrdnjama iz CINJENICE.md. Besplatni Buffer drži najviše 10 zakazanih objava, pa zakazuj tjedan po tjedan.
4. **Outreach:** skill `bukoteka-outreach` (nacrti u Gmailu + evidencija).
5. **Paket za odobrenje:** jedan Google Doc na Driveu „Bukoteka — prodajni tjedan <datum>” u mapi Bukoteke (id mape 1ZNcUAWdJs8dSySFaXcn4nWt2FN22Kj54) s:
   - brojkama tjedna (tablica, usporedba s prošlim tjednom),
   - poveznicom na pull request objave,
   - tekstovima Facebook objava,
   - brojem e-mail nacrta i popisom salona (samo naziv i grad),
   - najviše 3 odluke za Ivana, svaka s preporukom.
   Na kraju javi Ivanu u chatu jednu poruku s poveznicom.
6. **Uči:** što je donijelo upite ili probe; sljedeći tjedan više toga. Ako 4 tjedna zaredom nema nijedne probe iz nekog kanala, predloži da ga ugasimo.

## Ne radimo
- Instagram i botove u pregledniku (zbog toga je Instagram Bukoteke ugašen).
- Masovne AI stranice, lažne recenzije, izmišljene brojke korisnika.
- Hladne poruke obrtnicima, WhatsApp ili SMS bez upita.
- Plaćene oglase bez Ivanova budžeta.

## Objava na web
Otvori PR prema `main` s grane sesije. Ako PR spada u trajno odobrenje za spajanje (CINJENICE.md, „Trajna odobrenja”) i provjere prolaze, spoji ga sam (`gh api -X PUT repos/Veloracare/bukoteka-web/pulls/<n>/merge -f merge_method=merge`) i javi Ivanu u tjednom paketu. Inače ga ostavi otvorenog za Ivana.
