from lib import *
y=2022
T={'i-024.png':'Heavy Trip','i-025.png':'Annette','i-026.png':'Tralala','i-027.png':'Haut et fort','i-029.png':'Africa mia','i-030.png':'Billie','i-031.png':'Indes galantes','i-032.png':"Que l'amour",'i-034.png':'Piano to Zanskar','i-035.png':'Soul Kids','i-036.png':'Coco'}
films=films_fromB(y,T)
for f in films:
    if f['t']=='Coco': f['b']='à partir de 7 ans'; f['m']="Animation / 2017 / 1h45 · Réalisé par Lee Unkrich, Adrian Molina"
    if f['t']=='Tralala': f['n']='Accompagné (sous réserve) par Jean-Marie Larrieu.'
    if f['t']=="Que l'amour": f['n']='Accompagné par Lætitia Mikles.'
films.insert(0,dict(t='Monte là-dessus !',img='i-018.png',b='ciné-concert',m='Film muet / États-Unis / 1923 / 1h07 · Réalisé par Fred Newmeyer et Sam Taylor',p=clean(seg(y,6,'Un jeune homme décide','Mise en musique')),c='Mise en musique : Fouad Achkir et Michel Macias',n='Pour les indécis, privilégiez la projection au Casino, il y a plus de places.'))
films+=[dict(t='Sametka, la chenille qui danse',img='i-040.png',m="Animation / 2015 / 39 min · Réalisé par Zdenek Miler, Fiodor Khitruk",p=clean(seg(y,10,'Le rideau se lève','La pie voleuse'))),
 dict(t='La Pie voleuse',m='Animation / 2015 / 35 min · Réalisé par Emanuele Luzzati, Giulio Gianini',p=clean(seg(y,10,"Programme de courts",'Contes musicaux'))),
 dict(t='Contes musicaux animés',m="Animation / 7 min · Réalisé par l'atelier de création de l'école de Poznan, Pologne",p=clean(seg(y,10,'Quand Vivaldi','a: participation')))]
d=dict(year=y,edition='7ᵉ édition',dates='11, 12 et 13 février 2022',
 lead="L'édition du redémarrage après la crise sanitaire, placée sous le signe d'Harold Lloyd accroché à son horloge dans le ciné-concert Monte là-dessus !",
 days=[
  dict(d='Vendredi 11 février',rows=[['20h30','cas','Ciné-concert : Monte là-dessus !']]),
  dict(d='Samedi 12 février',rows=[['11h','cas','Africa mia'],['14h','ptg',"Que l'amour, accompagné par Lætitia Mikles"],['14h30','cas','Soul Kids'],['14h30','Farfadets',"Courts métrages d'animation : Sametka, La Pie voleuse, Contes musicaux animés"],['17h30','cas','Haut et fort'],['17h30','ptg','Ciné-concert : Monte là-dessus !'],['20h30','cas','Tralala, accompagné (sous réserve) par J.-M. Larrieu'],['21h','ptg','Concert avec Adamée']]),
  dict(d='Dimanche 13 février',rows=[['11h','cas','Billie'],['14h30','cas','Indes galantes'],['14h30','ptg','Piano to Zanskar'],['14h30','Farfadets','Coco'],['17h30','cas','Annette'],['17h30','ptg','Heavy Trip'],['20h30','ptg','Concert avec Azawan']],note='Comptoir restauration et bar, formules à emporter, dans le respect des consignes sanitaires en vigueur.')],
 films=films,
 music=[dict(t='Adamée',img='i-019.png',w='Samedi 12 février, 21h · Petit Théâtre de la Gare',p=paras(seg(y,6,'Adamée unit','Lisa, Margot')),c='Lisa, Margot et Mylène : chant'),
        dict(t='Azawan',img='i-020.png',w='Dimanche 13 février, 20h30 · Petit Théâtre de la Gare',p='Avec ses compositions, Azawan propose une musique généreuse et dynamique qui se chante en langues multiples.',c='Fouad Achkir : voix, percussions · Pierre Michel Grade : guitares, bouzouki · Jean Jadaud : basse, drums pedals')],
 texts=[dict(t='Édito',p=paras(between(y,3,'étlito\n'))),
        dict(t='Cinéziq jeune public',p=paras(seg(y,4,'Bien en amont','Le centre de loisirs'))+['Le centre de loisirs des Farfadets et le Foyer des Jeunes à Argelès-Gazost : '+clean(between(y,4,'Foyer des Jeunes à Argelès-Gazost\n','Le collège')),'Le collège du Haut Lavedan à Pierrefitte-Nestalas (5 séances en amont du festival) : '+clean(between(y,4,'(5 séances en amont du festival)\n','BULLETIN'))])],
 extra_imgs=[dict(img='i-012.png',alt="Harold Lloyd accroché à l'horloge")],
 contact="13 route de l'Aubisque, 65400 Argelès-Gazost · cineziq@gmail.com · www.cineziq.com · Tél. 06 72 96 39 26")
save(y,d,fix=[('Cinezig','Cineziq'),('CINEZIO','CINEZIQ'),('Monte la dessus','Monte là-dessus'),('? 11 faut','? Il faut'),('programme 2027','programme 2022'),('proposés,trois','proposés, trois'),('Heawy','Heavy'),('fév17','fév 17'),('dim13','dim 13'),("«l'italienne à Alger»","« L'Italienne à Alger »"),('où Trois rois','où trois rois')])
print(len(films))
