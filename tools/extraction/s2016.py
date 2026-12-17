from lib import *
y=2016
T={'i-026.png':'8 Mile','i-027.png':"Chante ton bac d'abord",'i-028.png':"À peine j'ouvre les yeux",'i-029.png':'Benda Bilili !','i-031.png':'Get On Up','i-032.png':'Chico et Rita','i-033.png':'Brasileirinho','i-034.png':'20 Feet from Stardom','i-036.png':'Crossing the Bridge','i-037.png':'Sugar Man','i-038.png':'Smoothie','i-039.png':'Whiplash','i-041.png':'Piano Forest','i-042.png':"Keep On Keepin' On",'i-043.png':'Amadeus','i-044.png':'Janis'}
films=[f for f in films_from(y) if f['img'] in T]
for f in films: f['t']=T[f['img']]
for f in films:
    if f['t']=='Sugar Man': f['m']=f['m'].replace('(2072)','(2012)').replace(' · Segerman',' Segerman')
    if f['t']=='8 Mile': f['b']='le choix des lycéens'
    if f['t']=='Smoothie': f['n']="Suivi d'un débat avec le réalisateur Jean-Henri Meunier."
d=dict(year=y,edition='1ʳᵉ édition',dates='26, 27 et 28 février 2016',cover='i-000.png',
 lead="La toute première édition : quinze films et trois apéros musicaux consacrés à la création musicale au cinéma, entre le Petit Théâtre de la Gare et le Cinéma Le Casino.",
 days=[
  dict(d='Vendredi 26 février',rows=[['18h','ptg','Ouverture du festival avec le film choisi par les lycéens : 8 Mile'],['19h30','ptg','Apéro musical avec Bocasrisas, Trio Lindo, la Jambe en bois'],['21h','ptg','Documentaire : Hommage à Bowie'],['22h','ptg','Entracte musical'],['23h','ptg','Documentaire : Hommage à Bowie, 2ᵉ partie'],['21h','cas',"À peine j'ouvre les yeux"]],note='Restauration sous le chapiteau au Petit Théâtre'),
  dict(d='Samedi 27 février',rows=[['10h30','ptg','Crossing the Bridge'],['14h15','ptg','Benda Bilili !'],['16h','ptg','Smoothie, suivi d\'un débat avec le réalisateur Jean-Henri Meunier'],['19h30','ptg','Apéro musical avec Lady Spancer Quartet'],['21h','ptg','20 Feet from Stardom'],['10h30','cas',"Chante ton bac d'abord"],['14h15','cas','Chico et Rita'],['21h','cas','Get On Up']],note='Restauration sous le chapiteau au Petit Théâtre, midi et soir'),
  dict(d='Dimanche 28 février',rows=[['10h30','ptg','Brasileirinho'],['14h','ptg','Piano Forest'],['16h30','ptg',"Keep On Keepin' On"],['19h','ptg','Apéro musical avec Vuelta a la fuente'],['10h30','cas','Sugar Man'],['14h30','cas','Whiplash'],['16h30','cas','Amadeus'],['21h','cas','Janis']],note='Restauration sous le chapiteau au Petit Théâtre, midi et soir')],
 films=films,
 music=[
  dict(t='Bocasrisas, Trio Lindo, la Jambe en bois',w='Vendredi 26 février, 19h30 · Petit Théâtre de la Gare',p='Apéro musical d\'ouverture.'),
  dict(t='Lady Spancer Quartet',w='Samedi 27 février, 19h30 · Petit Théâtre de la Gare',img='i-022.png',p=clean(between(y,6,'APÉRO MUSICAL AVEC : ce pence NE','Documentaire : TWENTY'))),
  dict(t='Vuelta a la fuente',w='Dimanche 28 février, 19h · Petit Théâtre de la Gare',img='i-024.png',c='Claire Gimatt : chant · José Manuel Gonzalez Diaz : chant · Alain « Alanito » Fourtine : guitare',p="À la fontaine, il y a des artistes comme la paquera de Jerez ! Alanito invite des artistes pour que nous sentions le vent du duende le plus pur du cante jondo !")],
 texts=[dict(t='Le mot du maire',p=paras(between(y,3,'LE MOT DU MAIRE','dupe')),s=''),
        dict(t='Le mot du collectif Cinéziq',p=paras(between(y,3,'LE MOT DU COLLECTIF CINEZIQ','Le collectif CINEZIQ')),s='Le collectif Cinéziq')],
 contact='13 route de l\'Aubisque, 65400 Argelès-Gazost · cineziq@gmail.com · Tél. 06 72 96 39 26')
save(y,d);print(len(films))
