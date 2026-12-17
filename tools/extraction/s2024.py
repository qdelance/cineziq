from lib import *
y=2024
T={'i-016.png':'Divertimento','i-017.png':'Summertime','i-028.png':'Brigitte Fontaine, réveiller les vivants','i-029.png':'Moonage Daydream','i-030.png':'The Girls in the Band','i-032.png':'Dans tes yeux, je vois mon pays','i-033.png':'Chasseuse de sons','i-034.png':'Rachid Taha, rockeur sans frontières','i-035.png':'Hallelujah, les mots de Leonard Cohen','i-037.png':'Le Grand Bal','i-039.png':'Nothing Compares','i-040.png':'Il Boemo','i-041.png':'Inu-Oh','i-043.png':'Ernest et Célestine, le voyage en Charabie','i-044.png':'Cesária Évora, la diva aux pieds nus'}
films=films_fromB(y,T)
for f in films:
    if f['t']=='Divertimento': f['b']='film des collégiens'
    if f['t']=='Summertime': f['b']='film des lycéens'; f['w']=None
    if f['t']=='Ernest et Célestine, le voyage en Charabie': f['m']='Animation / 2022 / 1h21 · Réalisé par Julien Chheng, Jean-Christophe Roger'
    if f['t']=='Inu-Oh': f['m']=f['m'].replace('Réalisé par Clio Barnard','Réalisé par Masaaki Yuasa')
    if f['t']=='Le Grand Bal': f['w']=None
    if f['t'].startswith('Rachid'): f['n']='En présence du réalisateur Thierry Guedj (sous réserve).'
    if f['t'].startswith('Dans tes yeux'): f['n']='En présence du réalisateur Kamal Hachkar.'
films.insert(0,dict(t='Gosses de Tokyo',img='i-027.png',b='ciné-concert',m='Film muet / Japon / 1932 / 1h40 · Réalisé par Yasujirō Ozu',w='ven 02 fév 20h00 Cinéma le Casino / dim 04 fév 14h00 Petit Théâtre de la Gare',p=paras(seg(y,7,"Les enfants d'un employé",'Mise en musique')),c="Mise en musique par Charlène Moura (saxophone, voix et objets sonores), Marek Kastelnik (piano), Fabien Duscombs (batterie), Sébastien « Bakus » Bacquias (contrebasse)",n="Le ciné-concert sera précédé du court métrage « Alice au pays de Cinéziq »."))
films.insert(1,dict(t='Alice au pays de Cinéziq',img='i-015.png',b='fait par les jeunes',m="Fiction / France / 2023 / court métrage, 8 min 30 · Réalisé avec les jeunes de l'Espace Jeunes d'Argelès-Gazost",p="Tout à coup Alice et ses amis perdent toute connexion sur leur téléphone. Comment la retrouver ? En osant traverser le miroir avec l'aide de l'Esprit de Cinéziq…"))
films.insert(12,dict(t='La Grande Magie',m='Fiction / France / 2023 / 1h50 · Réalisé par Noémie Lvovsky · avec Denis Podalydès, Sergi López, Noémie Lvovsky',w='sam 03 fév 15h30 Cinéma le Casino',p=clean(seg(y,9,'France, les années 20','\n\n'))))
d=dict(year=y,edition='9ᵉ édition',dates='2, 3 et 4 février 2024',
 lead="Neuvième édition : Gosses de Tokyo d'Ozu en ciné-concert, une large place aux documentaires, et un court métrage réalisé par les adolescents de l'Espace Jeunes.",
 days=[
  dict(d='Vendredi 2 février',rows=[['18h30','cha','Apéro mix musical'],['20h','cas','Ciné-concert : Gosses de Tokyo'],['20h','ptg','Inu-Oh'],['22h','ptg','Concert avec TRUCS']],note='Restauration sur place le soir'),
  dict(d='Samedi 3 février',rows=[['11h','cas','Le Grand Bal'],['11h','ptg','Hallelujah, les mots de Leonard Cohen'],['14h','cas','Ernest et Célestine, le voyage en Charabie'],['14h','ptg','Brigitte Fontaine, réveiller les vivants'],['15h30','cas','La Grande Magie'],['15h30','ptg','Rachid Taha, rockeur sans frontières (en présence du réalisateur, sous réserve)'],['17h30','cas','Summertime'],['17h30','ptg','Dans tes yeux, je vois mon pays (en présence du réalisateur)'],['18h30','cha','Scène musicale locale'],['20h30','cas','Divertimento'],['20h30','ptg','Chasseuse de sons'],['22h','cha',"Concert avec La Fanfare de l'ours"]],note='Restauration sur place midi et soir'),
  dict(d='Dimanche 4 février',rows=[['11h','cas','Cesária Évora, la diva aux pieds nus'],['11h','ptg','The Girls in the Band'],['14h','cas','Il Boemo'],['14h','ptg','Ciné-concert : Gosses de Tokyo'],['17h','cas','Moonage Daydream'],['17h','ptg','Nothing Compares'],['20h30','ptg','Concert avec Ougarit']],note='Restauration sur place midi et soir · Amène ton gobelet !')],
 films=films,
 music=[dict(t='TRUCS',img='i-022.png',w='Vendredi 2 février, 22h · Petit Théâtre de la Gare',p=clean(seg(y,6,'Les sonnailles','Alexis Toussaint & Romain Colautti - duo')),c='Alexis Toussaint et Romain Colautti : duo batterie, percussions et sonnailles'),
        dict(t='Scène musicale',img='i-025.png',w='Samedi 3 février, 18h30 · Chapiteau',p=clean(seg(y,6,'Essaie la scène','sam 03 fév 22h'))),
        dict(t="La Fanfare de l'ours",img='i-023.png',w='Samedi 3 février, 22h · Chapiteau',p=clean(seg(y,6,"La fanfare de l'ours n'hiberne",'dim 04 fév'))),
        dict(t='Ougarit',img='i-024.png',w='Dimanche 4 février, 20h30 · Petit Théâtre de la Gare',p=paras(seg(y,6,'Ougarit est un duo','Alain Angeli')),c='Alain Angeli : saxophone · Cyrille Marche : basse acoustique')],
 texts=[dict(t='Édito',p=paras(between(y,3,'étiito\n'))),
        dict(t="Les actions d'éducation à l'image",p=paras(seg(y,4,"Ils s'appellent",'Fiction/ France/ 2023')))],
 contact="13 route de l'Aubisque, 65400 Argelès-Gazost · cineziq@gmail.com · www.cineziq.com · Tél. 07 81 35 21 65")
save(y,d,fix=[('Cinezig','Cineziq'),('CINEZI0','CINEZIQ'),('CINEZIO','CINEZIQ'),('festival 2024 |','festival 2024 !'),('Théatre','Théâtre'),('tout à tour','tour à tour'),('autre amateurs','autres amateurs'),('la Jème','la 9ᵉ'),('nait','naît'),('thémes','thèmes'),('frontiéres','frontières'),('ltalie','Italie'),('Vojt ch','Vojtěch'),('« 1 Boemo »','« Il Boemo »'),('Lôpez','López'),('fév17','fév 17'),('fév14','fév 14'),('pendant.une','pendant une'),('Myslivecek','Mysliveček')])
print(len(films))
