from lib import *
y=2018
T={'i-040.png':'Éclairage intime','i-041.png':'Le Salon de musique','i-043.png':'La Leçon de piano','i-045.png':'Patti Cake$','i-046.png':'Don Giovanni','i-047.png':'Walk the Line','i-048.png':'Bagarres au King Créole','i-050.png':'Trois couleurs : Bleu','i-051.png':'Barbara','i-052.png':'Valse pour Monica','i-053.png':'Félicité','i-055.png':'Le Chanteur de Gaza','i-056.png':'Free Dance','i-057.png':'Le Tango des nuits finlandaises','i-058.png':"Confession d'un disparu",'i-060.png':'A Film About Kids and Music, Sant Andreu Jazz Band','i-061.png':'Chavela Vargas','i-062.png':'Pianomania','i-063.png':'I Go Back Home : Jimmy Scott','i-065.png':'Le Vent dans les roseaux et Cie','i-066.png':"Rubato et autres courts de l'ESMA",'i-067.png':'Coco'}
films=[f for f in films_from(y) if f['img'] in T]
for f in films:
    f['t']=T[f['img']]
    m=re.search(r'à pa\S* de (\d+) ans',f['m']+' '+B if (B:='') else f['m'])
    f['m']=re.sub(r'\s*·?\s*SANT ANDREU JAZZ BAND\s*·?','',f['m'])
    f['m']=re.sub(r'\s*·?\s*à pa\S* de \d+ ans\s*·?',' · ',f['m']).strip(' ·')
    if f['t']=='Chavela Vargas': f['m']=f['m'].replace(' · Avec Keenan Kampa, Nicholas Galitzine, Jane Seymour','')
    if f['t']=='A Film About Kids and Music, Sant Andreu Jazz Band': f['m']=f['m'].replace('(2072)','(2012)')
    if f['t']=='Patti Cake$': f['m']=f['m'].replace(' · Dhananjay',' Dhananjay')
for x in films:
    if x['t'].startswith('Rubato'):
        x['m']="Film d'animation réalisé par Félix Ferrand, Florian Magnin, Jordan Mercredi, Corentin Provost, Marjolaine Robin (2015) · Durée : 1h45";x['p']=re.sub(r'^.*?Durée ?:\s*1h45\s*','',x['p'])
for f,a in [('Le Vent dans les roseaux et Cie','à partir de 4 ans'),('Coco','à partir de 6 ans'),("Rubato et autres courts de l'ESMA",'à partir de 7 ans')]:
    for x in films:
        if x['t']==f: x['b']=a
films.insert(0,dict(t='Les Hommes le dimanche',img='i-024.png',b='ciné-concert',m='Fiction réalisée par Robert Siodmak (1929) · Durée : 1h16 · Avec Brigitte Borchert, Christl Ehlers, Annie Schreyer',
  p=paras(seg(y,4,'Cineziq a proposé','Eric Avondo'))+[clean(between(y,4,'Schreyer\n','\n\n\n') if False else "Cinq personnages jouent dans ce film les mêmes rôles qu'ils tiennent dans la vie : chauffeur de taxi, vendeuse de chaussures, vendeuse de disques, représentant en vin, figurant. Ils sont simplement des hommes et des femmes de la ville. Wolfgang fait la connaissance de Christl et l'invite à l'accompagner à un pique-nique, le lendemain, à la plage du Wannsee, haut lieu de loisirs berlinois. Le même soir, un ami, Erwin, et sa femme, Annie, se disputent alors qu'ils avaient prévu d'aller au cinéma. Le jour d'après, Erwin se lève et rejoint seul Wolfgang. Christl est là, avec son amie Brigitte. Le quatuor se rend à la plage…")],
  c='Mise en musique par Eric Avondo (guitare électrique), Colin Jore (basse, contrebasse), Fabien Vergez (sax ténor), Fabien Duscombs (batterie)'))
films.insert(1,dict(t='Om Shanti Om',img='i-031.png',b='un dimanche à Bollywood',m='Fiction réalisée par Farah Khan (2007) · Durée : 2h42 · Avec Shah Rukh Khan, Arjun Rampal, Kiron Kher',
  p=[clean(between(y,7,'Kiron Kher\n','Projection dimanche'))]+paras(between(y,7,'Pouvait on','Fiction réalisée par Farah')),
  n="Projection dimanche 25 février à 11h salle de la Terrasse. Repas indien à 12h30 suivi de la 2ᵉ partie du film à 13h30. Réservation pour le repas auprès de l'équipe de Cinéziq jusqu'au samedi 24/02 au soir."))
d=dict(year=y,edition='3ᵉ édition',dates='23, 24 et 25 février 2018',
 lead="« Musique et amour au cinéma » : la troisième édition rouvre l'ancienne salle de la Terrasse, propose un dimanche à Bollywood et le ciné-concert Les Hommes le dimanche.",
 days=[
  dict(d='Vendredi 23 février',rows=[['19h','cha','Ouverture du festival avec La Fanfare du fond du bus et plus si affinités'],['20h30','cas','Patti Cake$'],['21h','ptg','Ciné-concert : Les Hommes le dimanche']],note='Restauration sous le chapiteau au Petit Théâtre'),
  dict(d='Samedi 24 février',rows=[['11h','cas','Don Giovanni'],['14h30','cas','Coco'],['17h','cas','Félicité'],['20h30','cas','Barbara'],['11h','ptg','Walk the Line'],['14h30','ptg','A Film About Kids and Music, Sant Andreu Jazz Band'],['17h','ptg','Le Salon de musique'],['21h','ptg','Bagarres au King Créole'],['11h','Salle de la Terrasse','I Go Back Home : Jimmy Scott'],['14h30','Salle de la Terrasse','Valse pour Monica'],['17h','Salle de la Terrasse',"Confession d'un disparu"],['20h30','Salle de la Terrasse','Le Tango des nuits finlandaises'],['17h','Farfadets','Le Vent dans les roseaux et Cie'],['19h','cha','Concert avec Le Mystère des éléphants'],['23h','cha','Concert avec Legraux Tobrogoï']],note='Restauration sous le chapiteau au Petit Théâtre, midi et soir'),
  dict(d='Dimanche 25 février',rows=[['11h','cas','Trois couleurs : Bleu'],['14h30','cas','Éclairage intime'],['17h','cas','La Leçon de piano'],['20h30','cas','Chavela Vargas'],['11h','ptg','Pianomania'],['14h30','ptg','Le Chanteur de Gaza'],['17h','ptg','Ciné-concert : Les Hommes le dimanche'],['11h','Salle de la Terrasse','Om Shanti Om, partie 1'],['12h30','Salle de la Terrasse','Entracte : repas indien'],['13h30','Salle de la Terrasse','Om Shanti Om, partie 2'],['17h','Salle de la Terrasse','Free Dance'],['14h30','Farfadets',"Rubato et autres courts de l'ESMA"],['19h','cha','Concert avec Turbo Niglo']],note='Restauration sous le chapiteau au Petit Théâtre, midi et soir')],
 films=films,
 music=[
  dict(t='La Fanfare du fond du bus',img='i-035.png',w='Vendredi 23 février, 19h · Chapiteau',p="La Fanfare du fond du bus, c'est un collectif de musique en tout genre qui reprend des thèmes incontournables de la musique de l'Est, du ska, du rock ou encore du reggae calypso. Des cuivres, des anches, des percussions, quelques cordes, un mégaphone (ou pas !)… Ouvrons cette troisième édition de Cinéziq en fanfare !"),
  dict(t='Le Mystère des éléphants',img='i-034.png',w='Samedi 24 février, 19h · Chapiteau',p=clean(between(y,8,"LEMISTÈRE DES ÉLÉPHANTS\n","Florian Triby")),c='Florian Triby : batterie · Christophe Dandieu : batterie · David Mimey : sax baryton · Laurent Hateau : sax alto · Loïc Papillon : sax ténor et soprano'),
  dict(t='Legraux Tobrogoï',img='i-037.png',w='Samedi 24 février, 23h · Chapiteau',p=clean(between(y,8,'«Legraux Tobrogoï»','Jeff Manuel')).join(['« Legraux Tobrogoï » ','']),c='Jeff Manuel : guitare · Colin Jore : contrebasse · Pablo Valat : trompette · Fabien Duscombs : batterie · Ritok Piko : sax ténor, flûte traversière · Yak Pouib : sax baryton'),
  dict(t='Turbo Niglo',img='i-038.png',w='Dimanche 25 février, 19h · Chapiteau',p="Libre et impétueux, le « Power Manouche » de Turbo Niglo s'affirme comme un JazzRockElectro, mutant et endiablé, sorte d'hybride qui brouille les pistes et explose les formats. Du rock progressif à l'électro, du jazz manouche à la musique orientale, des « Doigts de l'Homme » à « Sonic Youth », autant d'influences digérées et réintroduites dans la musique du Turbo Niglo.",c='Sami Chaibi et Mike Davis : guitares')],
 texts=[dict(t='Le mot du collectif Cinéziq',p=paras(between(y,3,'le mot du collectif Cineziq','le mot de la mairie'))),
        dict(t='Le mot de la mairie',p=paras(between(y,3,'le mot de la mairie','\n1\n')))],
 contact="13 route de l'Aubisque, 65400 Argelès-Gazost · cineziq@gmail.com · Tél. 06 72 96 39 26")
save(y,d,fix=[('Cinezig','Cineziq'),('3*médition','3ᵉ édition'),('latrompinette','la trompinette'),('mutinel!','mutine !'),('ÉRAELE','collective'),('cethomme etses','cet homme et ses'),('0-Z,','O-Z,'),('associal','asocial'),('Myslive ek','Mysliveček'),('Väclav','Václav'),('{2010}','(2010)'),(' .','.')])
print(len(films))
