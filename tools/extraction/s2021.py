from lib import *
y=2021
d=dict(year=y,edition='Édition 2021',dates='26 et 27 juin 2021',
 lead="Une année quasi annulée en raison du COVID-19. Cinéziq a tout de même proposé, en juin, un ciné-concert en deux séances au Petit Théâtre de la Gare.",
 covid="En raison de la crise sanitaire liée au COVID-19, l'édition 2021 du festival a été quasiment annulée.",
 days=[dict(d='Samedi 26 juin',rows=[['20h30','ptg','Ciné-concert : Le Vent']]),
       dict(d='Dimanche 27 juin',rows=[['17h30','ptg','Première partie : spectacle des enfants des Farfadets'],['17h30','ptg','Suivi du ciné-concert : Le Vent']])],
 films=[dict(t='Le Vent',img='i-000.png' if False else 'le-vent.png',b='ciné-concert',m='Film muet de Victor Sjöström (1928) · Mis en musique par Éric Chafer et Christophe Paris',p="Film muet de Victor Sjöström de 1928, mis en musique en direct par Éric Chafer et Christophe Paris. Le dimanche, la séance s'ouvre avec un spectacle des enfants du centre de loisirs des Farfadets.",n='Participation libre · Réservation : cineziq@gmail.com ou 06 83 26 38 22')],
 contact="13 route de l'Aubisque, 65400 Argelès-Gazost · cineziq@gmail.com · Réservation : 06 83 26 38 22")
save(y,d);print(1)
