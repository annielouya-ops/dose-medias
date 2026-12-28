# Règles éditoriales TikTok DOSE (à appliquer à chaque lot)

Charte éditoriale complète : https://claude.ai/code/artifact/ed81b035-6a03-4526-a1ed-30ec4941923b

## Cadre
- Objectif : 5 000 abonnés fin décembre 2026. Cible : entrepreneurs et dirigeants de TPE.
- 2 posts par jour, 10 h et 18 h (heure de Cayenne, America/Cayenne).
- Phase de TEASING : ne jamais citer le Score DOSE ni le Chronotype DOSE (réservés aux acheteurs). Ne pas dévoiler le contenu de la formation. CTA = « abonne-toi pour suivre le lancement » ou une question.
- TUTOIEMENT obligatoire dans les publications. Ton : exigeant, bienveillant, inspirant, sans jargon.
- Piliers : Juste dose (pédagogie) 35 %, Énergie du dirigeant 25 %, Dose de réalité (idées reçues) 20 %, Coulisses 20 %.
- Pas de conseil médical, pas de promesse de revenus. Chiffres toujours sourcés sur le visuel.
- Tout propos à la première personne d'Annie (coulisses) doit être signalé pour vérification.

## Couleurs
- Marine #002360 = expertise et méthode ; Sauge #7A8B6F = évaluation et progression (auto-questionnements) ;
  Crème #F5F0E6 = inspiration, storytelling, coulisses ; Terracotta #C1653D = réservé aux temps forts du lancement.
- ROTATION OBLIGATOIRE sur la grille : beige(crème) → vert(sauge) → marine → beige… Jamais deux couleurs identiques
  à la suite, trois couleurs différentes sur trois posts consécutifs. Réordonner les contenus plutôt que les recolorer.
- Typo : Montserrat (titres), Fraunces (texte). Polices : télécharger depuis github.com/google/fonts (ofl/montserrat, ofl/fraunces) dans ~/.fonts.

## Chaîne technique
1. Visuels 1080x1920 via _outils/render.py (Playwright + Chromium), un dossier JSON de slides par post (voir exemple_semaine1.py).
2. Vidéos texte : frames PNG + ffmpeg (xfade, piste audio muette).
3. Convertir en JPG qualité 85, déposer dans ce dépôt : AAAA-MM-JJ_slug/01.jpg… ou video.mp4, git push sur main.
4. Metricool (brand id 7389635, fuseau America/Cayenne) : createScheduledPost, provider tiktok, media = URLs
   https://raw.githubusercontent.com/annielouya-ops/dose-medias/main/<dossier>/<fichier>, tiktokData.title obligatoire,
   autoAddMusic true pour les carrousels. Créer en BROUILLON (draft true) : Annie valide avant publication.

## Retour d'expérience semaine 1 (13-17 octobre) — règles ajoutées le 18 octobre
Bilan : 2 136 vues, 32 J'aime, 15 partages, 0 commentaire, 3 abonnés. Meilleurs posts : « DOSE, c'est quoi ? » (548 vues),
« Matin ou soir ? » (288), « 5 signaux » (229), « Travailler plus ? » (225). Pire : vidéo texte muette « Je lance une méthode » (52).
- Plus de vidéos texte muettes : uniquement des carrousels (musique automatique), 10 par semaine.
- Appels à l'action BINAIRES et faciles à commenter : « Tu es plutôt A ou B ? », « Écris 1 ou 2 », « oui ou non ».
  Ne plus poser de questions intimes ou chiffrées (épuisement, heures travaillées) : personne n'y répond en public.
- Privilégier les sujets qui ont marché : choix A/B sur l'organisation, check-lists de signaux, idées reçues chiffrées.
- Face caméra : 2 vidéos par semaine (au lieu de 5), 15 à 20 secondes, filmées au téléphone sans montage, ~20 minutes de tournage.
  Scripts très courts : 1 phrase d'accroche, 2 ou 3 phrases de corps, 1 question binaire de fin. Annie les publie elle-même
  depuis l'application TikTok (son tendance), le dimanche à 10 h et à 18 h. Les créneaux du lundi sont remplis par des carrousels
  préparés dans le lot précédent.
- Le compte TikTok est probablement personnel : portée et taux de visionnage indisponibles dans Metricool. Le rappeler à Annie
  tant que ces données manquent (passage en compte professionnel gratuit dans les réglages TikTok).

## Retour d'expérience semaine 2 (19-26 octobre) — bilan du 26 octobre
Bilan (Metricool, 10 carrousels publiés du 19 au 23) : 2 119 vues (212 par post, contre 178 en semaine 1), 18 J'aime, 5 partages,
0 commentaire, abonnés 3 → 7 (+4, dernier relevé le 22/10). Portée et taux de visionnage toujours indisponibles (compte personnel).
Meilleurs : « La règle des 2 minutes » (360 vues, 5 J'aime), « Tu portes tout seul ? » (320), « 5 signes que ton agenda te dirige » (251).
Pires : « Tes mails : A ou B ? » (55), « Ce que DOSE ne sera pas » (132), « Le multitâche » (167).
INCIDENT : les 2 posts du samedi 24/10 (« Dormir moins », « Couper le week-end ») ont échoué : « You have reached your Metricool account limit »
(plan gratuit, environ 20 posts programmés par mois). Ils restent inédits et réutilisables.
- Leçon : les règles et méthodes nommées et les check-lists « X signes que… » marchent le mieux ; les profils A/B et les coulisses
  « déclaratives » sur DOSE marchent moins bien. Les CTA binaires ne génèrent toujours aucun commentaire : tester un vote qui a une
  conséquence (« c'est toi qui choisis le prochain sujet ») et demander à Annie de répondre elle-même aux premiers commentaires.
- Rythme actuel (+4 abonnés par semaine) très loin de l'objectif de 5 000 fin décembre : il faudra des formats plus viraux
  (face caméra, tendances) et/ou de la promotion, pas seulement plus de carrousels.
- Quota Metricool : 12 posts par semaine dépassent le plan gratuit. Vérifier le quota avant chaque lot.

## Décision du 1er novembre — forfait gratuit Metricool (20 publications par mois)
- Annie reste sur le forfait gratuit : 1 carrousel par jour, du lundi au vendredi à 18 h (environ 20 par mois). Rien le samedi ;
  le dimanche reste réservé aux 2 vidéos face caméra publiées par Annie depuis TikTok (hors Metricool).
- Programmé le 1er/11 (validé par Annie) : 2/11 patron-ne-sarrete-jamais (marine), 3/11 pauses (crème), 4/11 goulot (sauge),
  5/11 urgent-ou-important (marine), 6/11 couper-le-week-end (crème), 9/11 piloter-ou-subir (sauge), 10/11 loi-de-parkinson (marine),
  11/11 c'est-toi-qui-choisis (crème), 12/11 voleurs-energie (sauge), 13/11 dormir-moins (marine). 10 posts sur 20 en novembre.
- En stock, validés, encore en brouillon dans Metricool : fermer-ta-journee et dose-en-3-mots (crème), dire-non et to-do-irrealiste (sauge),
  dirigeant-gere-seul et tout-est-important (marine). Ils couvrent la semaine du 16 au 20/11 (+1). Ne pas recréer de lot de 12 :
  préparer seulement ce qui manque, en tenant compte du quota restant du mois.
- Le vote « C'est toi qui choisis » (11/11) promet le sujet gagnant la semaine suivante : le prévoir dans le lot du 16/11.

## Retour d'expérience semaine 3 (26 octobre - 1er novembre) — bilan du 2 novembre
Bilan : 0 post publié. Dernier post en ligne : 23/10. Les 2 posts du 26/10 ont échoué (quota), le lot du 27/10 est resté en brouillon jusqu'à
la décision du 1er/11. Donc 0 vue, 0 J'aime, 0 partage, 0 commentaire sur la semaine. Abonnés : inconnu, dernier relevé 7 le 22/10.
Cumul des 20 posts du 13 au 23/10 : 4 262 vues (213 par post), 51 J'aime, 21 partages, 0 commentaire. Meilleurs : « DOSE, c'est quoi ? » (548),
« La règle des 2 minutes » (360), « Tu portes tout seul ? » (320). Pires : vidéo muette « Je lance une méthode » (56), « Tes mails : A ou B ? » (55*), « Ce que DOSE ne sera pas » (132*).
- Quota confirmé : 20 posts publiés en octobre, échec dès le 21e (24/10). La limite s'applique à la publication, pas à la création du brouillon.
- ALERTE DONNÉES : Metricool n'a aucune donnée d'évolution du 24/10 au 1er/11, et les vues de chaque post de la semaine 2 sont strictement identiques
  au relevé du 26/10. La synchronisation semble figée depuis le 23/10 environ. *Les chiffres du 23/10 ont sans doute été relevés quelques heures après
  publication : ne pas en conclure que les A/B ou les coulisses échouent. À revérifier dans l'application TikTok.
- Aucune vidéo face caméra n'apparaît dans Metricool (18/10, 25/10, 1er/11) : à confirmer avec Annie (non publiées, ou non remontées).
- Leçon : 10 jours de silence sont le pire scénario pour l'algorithme. Vérifier chaque lundi que le post suivant est bien programmé (draft false),
  pas seulement en brouillon. Pas de nouveau lot sans nouvelles données : attendre les chiffres des posts de novembre avant de produire.
- Lot du 2/11 : aucun carrousel créé (règle du 1er/11). Planning complet jusqu'au 13/11, stock de 6 jusqu'au 23/11. Quota novembre : 10 engagés, 6 en stock,
  4 places libres pour le 24-27/11, dont le sujet gagnant du vote du 11/11.

## Retour d'expérience semaine 4 (2-8 novembre) — bilan du 9 novembre
Publiés (Metricool, statut « Published ») : 5 carrousels à 18 h, du 2 au 6/11 (patron-ne-sarrete-jamais, pauses, goulot, urgent-ou-important,
couper-le-week-end). Le planning a tenu : fin des 10 jours de silence.
Chiffres : AUCUNE donnée dans Metricool pour ces 5 posts (vues, J'aime, partages, commentaires vides) et aucune donnée d'évolution des abonnés
depuis le 22/10 (dernier relevé : 7). La publication fonctionne, mais la synchronisation des statistiques TikTok est bloquée depuis le 23/10 :
impossible d'identifier les meilleurs et pires posts de la semaine ni de savoir si les CTA binaires génèrent des commentaires.
- Action demandée à Annie : reconnecter le compte TikTok dans Metricool (Réglages > Connexions) et passer le compte en professionnel ; en attendant,
  relever à la main dans l'application TikTok les vues, commentaires et abonnés des 5 posts et du vote du 11/11.
- Leçon : sans données, on continue sur les formats qui marchaient en octobre (règles nommées, check-lists « X signes / X questions », idées reçues chiffrées).

## Lot du 9 novembre — planning 16-27/11 (forfait gratuit, 20 posts en novembre)
- Stock validé, remis en brouillon aux nouvelles dates (rotation après dormir-moins marine du 13/11) : 16 fermer-ta-journee (crème), 17 to-do-irrealiste (sauge),
  19 dose-en-3-mots (crème), 20 dire-non (sauge), 23 tout-est-important (marine), 26 dirigeant-gere-seul (marine).
- Nouveaux brouillons : 18/11 deleguer-sans-tout-perdre (marine, option 1 du vote), 24 dose-fait-le-poison (crème), 25 avant-une-reunion (sauge),
  27 syndrome-imposteur (crème). 1er/12 tete-qui-tourne-le-soir (marine, option 2 du vote, gardée pour décembre).
- SI L'OPTION 2 GAGNE LE VOTE : échanger les dates des deux posts (18/11 <-> 1er/12) et reprendre la phrase « Tu l'as choisi en commentaire » dans la légende du 18/11.
- Novembre = 20 publications avec ce planning : rien le 30/11.

## Retour d'expérience semaine 5 (9-15 novembre) — bilan du 16 novembre
Publiés (Metricool, statut « Published ») : 5 carrousels à 18 h, du 9 au 13/11 (piloter-ou-subir, loi-de-parkinson, c'est-toi-qui-choisis,
voleurs-energie, dormir-moins). 10 posts publiés en novembre, 0 échec.
Chiffres : toujours AUCUNE donnée dans Metricool (vues, J'aime, partages, commentaires vides pour les 10 posts de novembre ; aucune évolution
des abonnés depuis le 22/10, dernier relevé 7). Résultat du vote du 11/11 et efficacité des CTA binaires : impossibles à mesurer d'ici.
ALERTE PLANNING : au 16/11 à l'ouverture, les 11 posts du lot du 9/11 (16-27/11 et 1er/12) sont TOUS encore en brouillon (draft true) :
sans validation d'Annie, rien n'est publié à partir du 16/11 à 18 h. Notification envoyée le 16/11.
- Aucun nouveau lot créé le 16/11 : novembre est plein (20 publications prévues, forfait gratuit) et aucune donnée nouvelle.
  Prochain besoin : décembre (2-4/12 puis à partir du 7/12), à préparer le 23/11 ou le 30/11 selon le quota et les chiffres.
- Leçon : la validation d'Annie est devenue le goulot. Lui demander de valider les lots par blocs (ou d'autoriser la programmation du stock déjà validé).
- 16/11 à 12 h : Annie a répondu « validé ». Les 11 posts (16-27/11 et 1er/12) sont passés en programmé (draft false) dans Metricool.

## Retour d'expérience semaine 6 (16-22 novembre) — bilan du 23 novembre
Publiés (Metricool, statut « Published ») : 5 carrousels à 18 h, du 16 au 20/11 (fermer-ta-journee, to-do-irrealiste, deleguer-sans-tout-perdre,
dose-en-3-mots, dire-non). 15 posts publiés en novembre, 0 échec. Le 23/11 (tout-est-important) et 24-27/11 + 1er/12 sont programmés (draft false).
Chiffres : toujours AUCUNE donnée dans Metricool (vues, J'aime, partages, commentaires vides pour les 15 posts de novembre ; abonnés : dernier relevé 7 le 22/10).
Meilleurs / pires posts, vote du 11/11, effet des CTA binaires : impossibles à mesurer depuis Metricool, 5e semaine consécutive sans statistiques.
- Leçon : sans données on vole à l'aveugle vers l'objectif de 5 000 ; la reconnexion TikTok dans Metricool (ou un relevé manuel par Annie) devient prioritaire
  sur la production de contenus. On garde les formats qui marchaient en octobre (check-lists, méthodes nommées, idées reçues chiffrées, vote avec conséquence).

## Lot du 23 novembre — planning 2-8/12 (forfait gratuit : 1er/12 déjà programmé, 6 posts engagés sur 20 en décembre)
- Brouillons : 2/12 decembre-sur-la-reserve (sauge, Énergie), 3/12 vote-sujet-de-decembre (crème, Coulisses, VOTE 1 = téléphone le soir / 2 = ta semaine en 15 min),
  4/12 methode-pomodoro (marine, Juste dose), 7/12 bilan-2026-en-4-questions (sauge, Juste dose), 8/12 stress-ca-motive (crème, Dose de réalité).
- Rotation : après 27/11 crème et 1er/12 marine, le crème « normal » du 2/12 aurait donné crème-marine-crème. Suite choisie : sauge, crème, marine, sauge, crème.
- LE SUJET GAGNANT DU VOTE DU 3/12 DOIT SORTIR LE JEUDI 10/12 À 18 H (promis sur le visuel) : à préparer dans le lot du 30/11, le perdant gardé pour plus tard.
- 23/11 : Annie a validé. Les 5 posts (2-8/12) sont passés en programmé (draft false).
- Relevé manuel d'Annie dans TikTok le 23/11 : 10 abonnés, 98 J'aime au total (contre 7 abonnés et 51 J'aime relevés par Metricool le 22-23/10).
  Soit +3 abonnés et environ +47 J'aime en un mois : le rythme reste très loin de l'objectif de 5 000 fin décembre.
- 23/11 : Annie a tourné à l'avance les 4 vidéos face caméra (Occupé ou utile, Le vote se termine, Ton dernier rendez-vous, Personne ne le fera). Les deux de réserve peuvent sortir le samedi, créneau vide.

## Retour d'expérience semaine 7 (23-29 novembre) — bilan du 30 novembre
SYNCHRONISATION RÉTABLIE : Metricool remonte de nouveau les vues, J'aime, partages et commentaires (19 posts de novembre sur 20 ; 27/11 pas encore remonté).
Portée et taux de visionnage toujours vides (compte personnel).
Semaine (4 posts remontés, 23-26/11) : 1 689 vues (422 par post), 5 J'aime, 3 partages, 0 commentaire. Abonnés : 10 au 26/11 (même chiffre que le relevé manuel du 23/11).
Meilleur : « C'est la dose qui fait le poison » (447). Pire : « Un dirigeant, ça gère seul ? » (379). Écart très faible : chaque post plafonne vers 400-480 vues.
Novembre (19 posts) : 8 268 vues (459 par post hors anomalie, contre 213 en octobre), 43 J'aime, 13 partages, 2 commentaires.
Top 3 de novembre : « Un vrai patron ne s'arrête jamais ? » (762 vues, 2 commentaires, les seuls du mois), « Urgent ou important » (567, 6 J'aime, 2 partages),
« Fermer ta journée » (476, 6 J'aime). Échecs : « Dormir moins » (11 vues : anomalie de diffusion à vérifier dans TikTok), « Voleurs d'énergie » (386),
vote du 11/11 (408 vues, 0 J'aime, 0 commentaire).
- Leçon : la régularité a doublé les vues par post, mais sans effet sur les abonnés (+3 en un mois). Les CTA binaires ne font pas commenter (2 commentaires sur 19 posts).
  Seule l'accroche « idée reçue provocante + chiffre fort sur le dirigeant » sort du plafond : la décliner (9/12 « Un vrai patron ne décroche jamais ? »).
  L'objectif de 5 000 abonnés fin décembre est hors d'atteinte au rythme actuel : il faudrait face caméra régulier, tendances, collaborations ou promotion.

## Lot du 30 novembre — planning 9-15/12 (forfait gratuit : 6 posts déjà programmés en décembre, 11/20 avec ce lot)
- Brouillons : 9/12 vrai-patron-ne-decroche-jamais (marine, Dose de réalité), 10/12 telephone-le-soir (sauge, Énergie, option 1 du vote du 3/12),
  11/12 3-indices (crème, Coulisses, teasing), 14/12 regle-1-3-5 (marine, Juste dose), 15/12 ta-semaine-en-15-minutes (sauge, Juste dose, option 2 du vote).
- Rotation après 7/12 sauge et 8/12 crème : marine, sauge, crème, marine, sauge.
- SI L'OPTION 2 GAGNE LE VOTE DU 3/12 : échanger les dates de 10/12 et 15/12 (deux sauges, la rotation tient) et adapter les légendes (« Le sujet du vote de jeudi dernier » / « L'autre sujet du vote »).
- 1er/12 : Annie a validé. Les 5 posts (9-15/12) sont passés en programmé (draft false).

## Retour d'expérience semaine 8 (30 novembre - 6 décembre) — bilan du 7 décembre
Publiés (Metricool, statut « Published ») : 4 carrousels à 18 h, du 1er au 4/12 (tete-qui-tourne-le-soir, decembre-sur-la-reserve, vote-sujet-de-decembre, methode-pomodoro). 0 échec.
Semaine : 2 019 vues (505 par post, contre 422 en semaine 7), 15 J'aime, 0 partage, 0 commentaire. Abonnés : 10 (inchangé depuis le 23/11, 0 gagné). Portée et taux de visionnage toujours vides.
Meilleurs : vote du 3/12 (717 vues, 2e meilleur score du compte, mais 0 J'aime et 0 commentaire), « Ta tête tourne encore à minuit ? » (453, 8 J'aime), « Pomodoro en 4 étapes » (433, 7 J'aime).
Pire : « Tu attaques décembre sur la réserve ? » (416, 0 J'aime). 27/11 « Imposteur » finalement remonté : 379 vues, 0 J'aime.
Vote du 3/12 : aucun commentaire, donc pas de gagnant ; l'option 1 (téléphone le soir) sort le 10/12 comme prévu, l'option 2 le 15/12.
Les vidéos face caméra du dimanche n'apparaissent toujours pas dans Metricool (aucune vidéo dans les statistiques TikTok).
- Leçon : les vues montent (505 par post) mais l'audience ne s'abonne pas et ne commente pas (0 commentaire, 0 abonné en 2 semaines). Le format « vote / sujet choisi » attire
  le plus de vues : on le garde (21/12), avec les méthodes nommées et le sommeil/soirée qui font le plus de J'aime. L'objectif de 5 000 abonnés fin décembre est hors d'atteinte.

## Lot du 7 décembre — planning 16-22/12 (forfait gratuit : 11 posts déjà programmés en décembre, 16/20 avec ce lot)
- NB : la consigne programmée demande 12 carrousels (10 h et 18 h) ; la décision du 1er/11 (forfait gratuit, 20 publications par mois) prime, sinon les posts échouent dès le 21e.
- Brouillons : 16/12 je-me-reposerai-en-janvier (crème, Dose de réalité), 17/12 mange-ta-grenouille (marine, Juste dose), 18/12 feter-tes-victoires (sauge, Énergie),
  21/12 premier-sujet-2027 (crème, Coulisses, VOTE 1 = ta rentrée de janvier sans te noyer / 2 = tes mails en 30 min par jour), 22/12 resolutions-qui-tiennent (marine, Juste dose).
- Rotation après 14/12 marine et 15/12 sauge : crème, marine, sauge, crème, marine.
- LE SUJET GAGNANT DU VOTE DU 21/12 DOIT SORTIR LA PREMIÈRE SEMAINE DE JANVIER (promis sur le visuel). Reste 4 publications en décembre pour 23-31/12.
- 7/12 : Annie a validé. Les 5 posts (16-22/12) sont passés en programmé (draft false).
- Résumé mensuel Metricool de novembre (e-mail du 3/12, transmis par Annie le 7/12) : 10 abonnés (+42,86 %, soit +3), 8 678 impressions (+85,74 % sur octobre), 59 interactions (-33,71 %), 20 publications. Cohérent avec nos relevés. Taux d'interaction en baisse : environ 0,7 % des vues en novembre contre environ 2 % en octobre. Les vues montent, l'engagement baisse.

## Retour d'expérience semaine 9 (7-13 décembre) — bilan du 14 décembre
Publiés (Metricool, statut « Published ») : 5 carrousels à 18 h, du 7 au 11/12 (bilan-2026-en-4-questions, stress-ca-motive, vrai-patron-ne-decroche-jamais,
telephone-le-soir, 3-indices). 0 échec. + 1 vidéo face caméra publiée par Annie le mer. 9/12 vers 17 h 48 (« Et si tu n'avais pas besoin d'en faire plus ? ») :
PREMIÈRE vidéo face caméra visible dans Metricool.
Carrousels : 1 967 vues (393 par post, contre 505 en semaine 8), 11 J'aime, 1 partage, 0 commentaire. Avec la vidéo : 2 332 vues, 16 J'aime, 5 partages, 0 commentaire.
Abonnés : 10 → 11 (+1, le 7/12). Portée et taux de visionnage toujours vides (compte personnel).
Meilleurs : « Un vrai patron ne décroche jamais ? » (443 vues, 3 J'aime), « Ton téléphone, le soir » (409, 4 J'aime, 1 partage), vidéo face caméra du 9/12 (365 vues, 5 J'aime, 4 partages :
meilleur engagement de la semaine). Pires : « Le stress, ça motive ? » (367, 2 J'aime), « Ton bilan 2026 » (370, 2 J'aime), « 3 indices » (378, 0 J'aime).
TRAÎNE LONGUE : « Pomodoro en 4 étapes » passe de 433 à 1 072 vues (record du compte, 10 J'aime) et le vote du 3/12 de 717 à 988. Les méthodes nommées continuent à circuler.
CTA binaires : 0 commentaire sur les 9 carrousels de décembre et sur la vidéo du 9/12.
- Leçon : les méthodes nommées gagnent dans la durée (Pomodoro) ; le face caméra d'Annie fait plus d'interactions que n'importe quel carrousel de la semaine (4 partages contre 1).
  Les coulisses « teasing » sans contenu utile (3 indices) font 0 J'aime : les réserver aux vrais temps forts. Objectif 5 000 hors d'atteinte (11 abonnés).

## Lot du 14 décembre — planning 23-30/12 (forfait gratuit : 16 posts déjà programmés en décembre, 20/20 avec ce lot)
- NB : la consigne programmée demande 12 carrousels (10 h et 18 h) ; la décision du 1er/11 (forfait gratuit, 20 publications par mois) prime.
- Brouillons : 23/12 tenir-au-mental (sauge, Énergie), 28/12 personne-ne-peut-me-remplacer (crème, Dose de réalité), 29/12 methode-ivy-lee (marine, Juste dose),
  30/12 client-qui-te-coute (sauge, Juste dose). Rien le 24, 25 et 31/12 (fêtes, quota atteint).
- Rotation après 21/12 crème et 22/12 marine : sauge, crème, marine, sauge.
- Prochain lot (21/12) : janvier, quota remis à zéro. Le sujet gagnant du vote du 21/12 doit sortir la première semaine de janvier.
- 16/12 : Annie a validé. Les 4 posts (23-30/12) sont passés en programmé (draft false). Décembre : 20/20 publications programmées.

## Retour d'expérience semaine 10 (14-20 décembre) — bilan du 21 décembre
Publiés (Metricool, statut « Published ») : 5 carrousels à 18 h, du 14 au 18/12 (regle-1-3-5, ta-semaine-en-15-minutes, je-me-reposerai-en-janvier,
mange-ta-grenouille, feter-tes-victoires). 0 échec. Instagram Dose : reprise lancée le 18/12 (1 ancien carrousel par jour à 12 h jusqu'au 1er/01, 3 publiés au 20/12).
Aucune vidéo face caméra dans Metricool cette semaine (ni le 13/12, ni le 20/12) : à confirmer avec Annie.
Carrousels : 1 982 vues (396 par post, contre 393 en semaine 9), 20 J'aime (contre 11), 3 partages, 0 commentaire. Abonnés : 11 (inchangé depuis le 7/12).
Meilleurs : « La règle du 1-3-5 » (497 vues, 4 J'aime), « Mange ta grenouille » (477, 6 J'aime, 1 partage), « Tu oublies de fêter tes victoires ? » (453, 2 J'aime, 1 partage).
Pires : « Ta semaine en 15 minutes » (192 vues : pire score depuis octobre, légende « L'autre sujet du vote »), « Je me reposerai en janvier ? » (363, mais 6 J'aime).
CTA binaires : toujours 0 commentaire (5e semaine de suite sur les carrousels). Pomodoro reste le record du compte (1 072).
- Leçon : les méthodes nommées restent en tête (1-3-5, grenouille) et les J'aime remontent (20, meilleure semaine de décembre). Présenter un post comme
  « l'autre sujet du vote » (le perdant) l'enterre : ne plus jamais l'écrire en accroche. Objectif 5 000 abonnés fin décembre définitivement hors d'atteinte (11).

## Lot du 21 décembre — planning 4-8/01/2027 (forfait gratuit : quota de janvier remis à zéro, 5/20 avec ce lot)
- Rien de nouveau du 22 au 28/12 : la semaine est déjà programmée (22, 23, 28/12) et décembre est plein (20/20). Rien le 31/12 et le 1er/01 (fêtes).
- Brouillons TikTok + Instagram (4:5, dossier ig/) à 18 h : 4/01 rentree-sans-te-noyer (crème, Coulisses/Juste dose, option 1 du vote du 21/12),
  5/01 relancer-un-client (marine, Dose de réalité), 6/01 repris-trop-vite (sauge, Énergie), 7/01 mails-en-30-minutes (crème, Juste dose, option 2 du vote),
  8/01 methode-3-3-3 (marine, Juste dose).
- Rotation après 28/12 crème, 29/12 marine, 30/12 sauge : crème, marine, sauge, crème, marine.
- Vote du 21/12 : les deux options sortent la première semaine (promesse tenue quel que soit le gagnant). Si l'option 2 gagne, échanger 4/01 et 7/01 (deux crèmes).
- Rendu Instagram : _outils/render_ig.py (1080x1350, mêmes specs que render.py, tailles réduites).
- Brouillons Metricool créés le 21/12 (draft true) : TikTok 478289566, 478289601, 478289637, 478289659, 478289703 ; Instagram 478290421, 478290452, 478290473, 478290507, 478290536 (4 au 8/01, 18 h).
- AKLK (marque Metricool 8970705 « Journal d'une entrepreneuse », TikTok + Instagram aklk.consulting) : aucune vidéo prévue du 22 au 28/12 (scripts à partir du mar. 5/01) ;
  dossier Drive « TikTok AKLK - vidéos à publier » vide au 21/12. Déjà programmés par Annie, Instagram seul : reels 28/12, 4/01, 8/01, 11/01 à 12 h, carrousel 21/12 à 12 h.
- 21/12 : Annie a validé. Les 10 posts (4-8/01, TikTok + Instagram) sont passés en programmé (draft false).

## Retour d'expérience semaine 11 (21-27 décembre) — bilan du 28 décembre
Publiés (Metricool, statut « Published ») : 3 carrousels TikTok à 18 h (21/12 premier-sujet-2027, 22/12 resolutions-qui-tiennent, 23/12 tenir-au-mental), rien du 24 au 27/12 (fêtes, prévu). 0 échec.
Instagram Dose : reprise quotidienne à 12 h, 7 publiés du 21 au 27/12. Aucune vidéo face caméra Dose dans Metricool (ni le 20/12, ni le 27/12).
Carrousels : 1 439 vues (480 par post, contre 396 en semaine 10), 9 J'aime, 2 partages, 0 commentaire. Abonnés : 11 (inchangé depuis le 7/12, 0 gagné en 3 semaines).
Meilleurs : « Tu tiens au mental, pas à l'énergie ? » (507 vues, 3 J'aime), vote du 21/12 (477, 0 J'aime, 1 partage), « Tes résolutions 2027 qui tiennent » (455, 6 J'aime, 1 partage). Écart faible : les 3 posts entre 455 et 507.
Vote du 21/12 : 0 commentaire, pas de gagnant ; les deux options sortent comme prévu (4/01 et 7/01). CTA binaires : 0 commentaire, 6e semaine de suite.
Pomodoro reste le record (1 078 vues). Décembre (17 carrousels TikTok publiés du 1er au 23/12) : 8 347 vues (491 par post), 58 J'aime, 6 partages, 0 commentaire, +1 abonné (10 -> 11).
- Leçon : la check-list « 4 signes que… » et l'idée reçue chiffrée restent les plus vues ; les J'aime suivent les sujets « utiles tout de suite » (résolutions, méthodes). Les vues par post montent
  (480) mais rien ne convertit en abonnés ni en commentaires : le levier n'est plus le sujet, c'est le format (face caméra d'Annie, réponses aux commentaires, appel à l'abonnement plus concret).
- AUTOPUBLISH (règle du 28/12) : la vidéo AKLK du 23/12 était en autoPublish false et n'est jamais sortie. Vérifié le 28/12 : tous les posts Dose et AKLK à venir sont en autoPublish true.
- FORFAIT : 34 publications Dose sorties en décembre (20 TikTok + 14 Instagram) sans échec, et 2 marques actives : la limite de 20 par mois ne semble plus s'appliquer. À confirmer par Annie
  avant de revenir à 2 carrousels par jour (10 h et 18 h).

## Lot du 28 décembre — planning 11-15/01/2027 (rythme validé : 1 carrousel par jour, lundi-vendredi 18 h ; janvier : 10 TikTok avec ce lot)
- La semaine du 29/12 au 4/01 était déjà programmée (29, 30/12, 4/01 ; rien le 31/12 et le 1er/01). Ce lot prépare la semaine suivante.
- Brouillons TikTok + Instagram (4:5) à 18 h : 11/01 decider-a-bout-de-batterie (sauge, Énergie), 12/01 deborde-donc-important (crème, Dose de réalité),
  13/01 time-blocking (marine, Juste dose), 14/01 regle-10-10-10 (sauge, Juste dose), 15/01 vote-sujet-de-janvier (crème, Coulisses, VOTE 1 = dire non à un client sans le perdre / 2 = ta pause de midi, la vraie).
- Rotation après 7/01 crème et 8/01 marine : sauge, crème, marine, sauge, crème.
- LE GAGNANT DU VOTE DU 15/01 SORT LA SEMAINE DU 18/01 (promis sur le visuel). Le perdant sort plus tard, sans jamais l'appeler « l'autre sujet du vote ».
- Brouillons Metricool créés le 28/12 (draft true, autoPublish true) : TikTok 489726672, 489726727, 489726782, 489726838, 489726884 ; Instagram 489726702, 489726756, 489726813, 489726858, 489726912.
- AKLK : rien à créer du 29/12 au 4/01. Déjà programmés par Annie (autoPublish true) : « Escapade toulonnaise » 29/12 12 h (TikTok + Instagram), « Je reste focus » 31/12 12 h (TikTok + Instagram, reprise de la vidéo du 23/12), reel Instagram 4/01 12 h. Scripts 1 à 4 à partir du 5/01 (tournage du 30/12).
- Dose face caméra du dim. 3/01 10 h : « Tout changer en janvier » ; dossier Drive DOSE vide au 28/12.
- 28/12 : Annie a validé (« VALID2 »). Les 10 posts (11-15/01, TikTok + Instagram) sont passés en programmé (draft false, autoPublish true). Nouveaux identifiants : TikTok 489963844, 489963888, 489963948, 489963998, 489964063 ; Instagram 489963865, 489963922, 489963972, 489964029, 489964084. Le « 2 » de sa réponse n'a pas été pris comme un accord pour 2 carrousels par jour : à confirmer.
