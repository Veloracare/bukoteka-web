# Ijekavica -> ekavica (srpski standard u Srbiji). Samo popis riječi; vlastita imena (Tijelovo, Stjepan, Škabrnje, Bogojavljenje) se ne diraju.
import re,sys
M={}
def add(*pairs):
    for a,b in pairs: M[a]=b
add(('cijelo','celo'),('cijelu','celu'),('cijelosti','celosti'),('cijela','cela'),('cijeli','celi'),('cijena','cena'),('cijene','cene'),('cijenu','cenu'),('cijeni','ceni'),('cjenovnik','cenovnik'),
('djelatnost','delatnost'),('djelatnosti','delatnosti'),('izmjena','izmena'),('izmjene','izmene'),('izmjenu','izmenu'),('izmjeni','izmeni'),('izmjenama','izmenama'),
('mjeri','meri'),('mjera','mera'),('mjere','mere'),('mjesta','mesta'),('mjestu','mestu'),('mjesto','mesto'),('mjesec','mesec'),('mjeseca','meseca'),('mjesečnih','mesečnih'),('mjesečno','mesečno'),('mjesečni','mesečni'),('mjesečna','mesečna'),
('najranije','najranije'),('nedjelja','nedelja'),('nedjelju','nedelju'),('nedjelje','nedelje'),('ponedjeljak','ponedeljak'),('ponedjeljka','ponedeljka'),('srijeda','sreda'),('srijedu','sredu'),('srijede','srede'),
('obavještenje','obaveštenje'),('obavještenja','obaveštenja'),('obavještenju','obaveštenju'),('podsjetnik','podsetnik'),('podsjetnika','podsetnika'),('podsjetnici','podsetnici'),
('poslijepodne','posle podne'),('poslije','posle'),('prije','pre'),('ovdje','ovde'),('gdje','gde'),('dolje','dole'),('negdje','negde'),('svugdje','svugde'),
('promijeni','promeni'),('promijene','promene'),('promijenili','promenili'),('promijeniti','promeniti'),('promijeniš','promeniš'),('promijenjen','promenjen'),('promijenjena','promenjena'),('promijenjeno','promenjeno'),('promijenio','promenio'),('promijenila','promenila'),
('mijenja','menja'),('mijenjati','menjati'),('mijenjaš','menjaš'),('mijenjaju','menjaju'),
('provjeri','proveri'),('provjere','provere'),('provjeru','proveru'),('provjera','provera'),('provjeravam','proveravam'),('provjeriti','proveriti'),('provjerite','proverite'),
('zamijeniti','zameniti'),('zamijeni','zameni'),('zamjena','zamena'),('zamjenu','zamenu'),('zamijenjen','zamenjen'),
('prenijeti','preneti'),('preneseni','preneseni'),('unijeti','uneti'),('unaprijed','unapred'),
('savjetovanje','savetovanje'),('savjet','savet'),('savjeti','saveti'),
('sljedeća','sledeća'),('sljedeći','sledeći'),('sljedećih','sledećih'),('sljedećeg','sledećeg'),('sljedeće','sledeće'),('sljedećem','sledećem'),('sljedeću','sledeću'),('posljednji','poslednji'),('posljednja','poslednja'),
('zahtjev','zahtev'),('zahtjeva','zahteva'),('zahtjevi','zahtevi'),('zahtjevu','zahtevu'),
('smije','sme'),('smiju','smeju'),('riječi','reči'),('riječ','reč'),('riješeno','rešeno'),('riješi','reši'),('riješiti','rešiti'),
('tijela','tela'),('tijelo','telo'),('vidjeti','videti'),('vidjeli','videli'),('vidjela','videla'),('vidio','video'),
('uspjela','uspela'),('uspjelo','uspelo'),('uspio','uspeo'),('uspjeli','uspeli'),('pobjede','pobede'),('pobjeda','pobeda'),('osjetljive','osetljive'),('osjetljivi','osetljivi'),('sjećanja','sećanja'),('sjećanje','sećanje'),
('vjerske','verske'),('vjerski','verski'),('zalijepi','zalepi'),('zalijepiti','zalepiti'),('zalijepiš','zalepiš'),
('premjesti','premesti'),('premjestite','premestite'),('premještati','premeštati'),('premješten','premešten'),('premještena','premeštena'),
('prijedlog','predlog'),('prijedlozi','predlozi'),('procjena','procena'),('procjenu','procenu'),('procjene','procene'),('podijeli','podeli'),('podijeliti','podeliti'),
('vrijeme','vreme'),('vremena','vremena'),('uvjeti','uslovi'),('uvjete','uslove'),('uvjetima','uslovima'),('uvjet','uslov'),
('dio','deo'),('dijela','dela'),('dijelu','delu'),('dijelovi','delovi'),('dvije','dve'),('lijepo','lepo'),('bijela','bela'),('cvijeće','cveće'),('vijesti','vesti'),('svijet','svet'),('mlijeko','mleko'),
('htio','hteo'),('htjela','htela'),('htjeli','hteli'),('želio','želeo'),('dopustio','dopustio'),('sjedni','sedni'),('pjesma','pesma'),('rješenje','rešenje'),('rješenja','rešenja'),('pogrešno','pogrešno'),
('naprijed','napred'),('vjerojatno','verovatno'),('odjeljak','odeljak'),('odjeljku','odeljku'),('mjestima','mestima'),('primjer','primer'),('primjera','primera'),('primjeri','primeri'),('primjeru','primeru'),('npr.','npr.'),('primijeni','primeni'),('primijeniti','primeniti'),('primjenjuje','primenjuje'),
('vrijedi','važi'),('vrijede','važe'),('vrijednost','vrednost'),('cjelodnevni','celodnevni'),('lijevo','levo'),('desno','desno'),('snijeg','sneg'),('sjever','sever'),('mjesecu','mesecu'),('mjeseci','meseci'),('mjesecima','mesecima'),('tjedan','nedelja'),
('ocijeni','oceni'),('ocjena','ocena'),('ocjenu','ocenu'),('uvijek','uvek'),('nikada','nikada'),('svjestan','svestan'),('obavijest','obaveštenje'),('obavijesti','obaveštenja'),('sjećaš','sećaš'),('vjerodostojno','verodostojno'),('zamijenjena','zamenjena'),('poslijeponoćni','posleponoćni'),('cijeloj','celoj'),('cijelog','celog'),('cijelom','celom'),('cijelim','celim'),
('dijeli','deli'),('dijele','dele'),('podijeljen','podeljen'),('mjesečne','mesečne'),('mjesečnu','mesečnu'),('mjesečnog','mesečnog'),('pjevanje','pevanje'),('rijetko','retko'),('vjerovatno','verovatno'),('bijelo','belo'),('lijek','lek'),('lijekovi','lekovi'),('stoljeće','stoleće'),('djeca','deca'),('djece','dece'),('djecu','decu'),('dječji','dečji'),('dječje','dečje'),('djevojka','devojka'),('zapamtio','zapamtio'),
('vremenski','vremenski'),('prijevod','prevod'),('prijevodi','prevodi'),('prijevoda','prevoda'),('prijelaz','prelaz'),('prijenos','prenos'),('osvježi','osveži'),('osvježen','osvežen'),('osvježeno','osveženo'),('osvježava','osvežava'),('prijenosa','prenosa'),('pripremljen','pripremljen'),
)
def case(src,dst):
    if src.isupper(): return dst.upper()
    if src[0].isupper(): return dst[0].upper()+dst[1:]
    return dst
pat=re.compile(r'(?<![\wčćžšđČĆŽŠĐ])('+'|'.join(sorted(map(re.escape,M),key=len,reverse=True))+r')(?![\wčćžšđČĆŽŠĐ])',re.I)
PROPER={'Tijelovo','Stjepan','Škabrnje','Bogojavljenje'}
def ek(s): return pat.sub(lambda m: case(m.group(0),M[m.group(0).lower()]),s)
if __name__=='__main__':
    print(ek(sys.stdin.read()),end='')
