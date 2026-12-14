"""Lot du 14 décembre 2026 (forfait gratuit Metricool, 20 publications par mois).
Usage : python3 lot_2026-12-14.py <dossier_de_travail> [ids...]
Le 1er-22/12 est déjà programmé (16 posts). Ce lot couvre les 4 dernières places de décembre : 23, 28, 29 et 30/12 à 18 h.
Rotation après 21/12 crème puis 22/12 marine : sauge -> crème -> marine -> sauge.
 23/12 sauge g01 | 28/12 crème g02 | 29/12 marine g03 | 30/12 sauge g04
"""
import json, subprocess, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render.py")
W = sys.argv[1] if len(sys.argv) > 1 else "."
G = "<p class='src' style='font-size:30px;margin-top:40px'>Glisse &rarr;</p>"
def cover(h1, sub="", kicker=""):
    k = f"<div class='kicker'>{kicker}</div>" if kicker else ""
    s = f"<div class='rule'></div><p class='it'>{sub}</p>" if sub else ""
    return {"cls": "center", "nofoot": True, "html": "{DROP_L}" + k + f"<h1>{h1}</h1>" + s + G}
def cta(h2, p):
    return {"cls": "center", "nofoot": True, "html": "{DROP_L}" + f"<h2>{h2}</h2><div class='rule'></div><p>{p}</p>"}
def s(html): return {"html": html}
def num(i, a, b): return s(f"<div class='num'>0{i}</div><h2>{a}</h2><p class='it'>{b}</p>")
ABO = "<br>Et abonne-toi pour la suite."
H = "#entrepreneur #chefdentreprise #tpe #justedose"
MMA = "Baromètre Fondation MMA des Entrepreneurs du Futur / Bpifrance Le Lab, juin 2025 (1 515 dirigeants)"
AG2R = "Baromètre AG2R La Mondiale / Ipsos bva, septembre 2026 (307 dirigeants de TPE-PME)"
LEE = "James Clear, «&nbsp;The Ivy Lee Method&nbsp;», jamesclear.com"
PARETO = "Principe de Pareto, popularisé par Joseph Juran&nbsp;: une règle empirique, pas une loi exacte"

posts = []
P = lambda **k: posts.append(k)

# Mercredi 23/12 — sauge, Énergie du dirigeant, check-list de signes (format gagnant)
P(id="g01", slug="2026-12-23_tenir-au-mental", date="2026-12-23T18:00:00", theme="sauge", pilier="Énergie du dirigeant",
  title="Tu tiens au mental, pas à l'énergie ?",
  text="82 % des dirigeants déclarent des troubles ou des douleurs, contre 59 % en 2021. Avant les fêtes, fais le point : 4 signes que tu tiens au mental, pas à l'énergie. Tu en coches au moins 1 ? Oui ou non ?\n\n#energie #findannee " + H,
  slides=[cover("4 signes que tu tiens au mental, pas à l'énergie", "Fais le point avant les fêtes.", "Énergie du dirigeant"),
   s(f"<div class='big'>82&nbsp;%</div><p>des dirigeants déclarent des troubles ou des douleurs. Contre 59&nbsp;% en 2021.</p><div class='src'>{MMA}</div>"),
   num(1, "Ton café est ta seule pause.", "Le déjeuner se prend devant l'écran, quand il se prend."),
   num(2, "«&nbsp;Ça ira mieux après…&nbsp;»", "Après le bouclage, après les fêtes, après janvier. Depuis septembre."),
   num(3, "Le samedi, tu t'effondres.", "Ton corps rattrape ce que ta semaine lui a pris."),
   num(4, "Tu avances parce qu'il le faut.", "Plus parce que tu en as envie."),
   cta("Tu en coches au moins 1&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Lundi 28/12 — crème, Dose de réalité (idée reçue + chiffre fort, déclinaison du meilleur post de novembre)
P(id="g02", slug="2026-12-28_personne-ne-peut-me-remplacer", date="2026-12-28T18:00:00", theme="creme", pilier="Dose de réalité",
  title="Personne ne peut te remplacer ?",
  text="« Personne ne peut me remplacer. » 46 % des dirigeants de TPE-PME le disent. Et si c'était le vrai risque pour ta boîte ? 3 petites doses pour commencer en 2027. Quelqu'un d'autre que toi sait faire ton travail ? Oui ou non ?\n\n#delegation #santedudirigeant " + H,
  slides=[cover("«&nbsp;Personne ne peut me remplacer.&nbsp;»", "Et si c'était le vrai risque pour ta boîte&nbsp;?", "Dose de réalité"),
   s(f"<div class='big'>46&nbsp;%</div><p>des dirigeants de TPE-PME disent qu'ils ne peuvent pas être remplacés.</p><div class='src'>{AG2R}</div>"),
   s(f"<div class='big'>56&nbsp;%</div><p>disent que s'arrêter quelques jours aurait des conséquences pour leur entreprise.</p><div class='src'>{AG2R}</div>"),
   s("<h2>Irremplaçable, c'est flatteur.</h2><p class='it'>C'est aussi ce qui rend ta boîte fragile. Et toi avec.</p>"),
   s("<div class='kicker'>3 petites doses pour 2027</div><ul><li>Écris la procédure d'une tâche que toi seul sais faire.</li><li>Choisis qui décide quand tu n'es pas là.</li><li>Teste une demi-journée sans toi en janvier.</li></ul>"),
   s("<h2>Une boîte qui tient sans toi</h2><p class='it'>te laisse enfin le droit de t'arrêter.</p>"),
   cta("Quelqu'un d'autre que toi sait faire ton travail&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Mardi 29/12 — marine, Juste dose, méthode nommée (Pomodoro : 1 072 vues, meilleur score du compte)
P(id="g03", slug="2026-12-29_methode-ivy-lee", date="2026-12-29T18:00:00", theme="marine", pilier="Juste dose",
  title="La to-do à 25 000 dollars",
  text="En 1918, un patron de l'acier a payé 25 000 dollars pour une méthode de to-do. Elle tient en 6 lignes : la méthode Ivy Lee. 4 étapes pour préparer ta reprise de janvier. Tu la testes à la rentrée ? Oui ou non ?\n\n#productivite #organisation " + H,
  slides=[cover("La to-do à 25&nbsp;000 dollars.", "La méthode Ivy Lee&nbsp;: plus de 100 ans, toujours efficace."),
   s(f"<div class='kicker'>1918</div><h2>Le patron de Bethlehem Steel teste la méthode du consultant Ivy Lee.</h2><p class='it'>3 mois plus tard, il lui fait un chèque de 25&nbsp;000 dollars.</p><div class='src'>{LEE}</div>"),
   num(1, "Le soir, écris 6 tâches pour demain.", "Pas une de plus."),
   num(2, "Classe-les par importance.", "La vraie importance, pas l'urgence."),
   num(3, "Demain, fais la n°1 jusqu'au bout.", "Puis la n°2. Une seule à la fois."),
   num(4, "Ce qui reste passe sur la liste du lendemain.", "Sans culpabilité. Et tu recommences."),
   s("<h2>Ta première liste&nbsp;?</h2><p class='it'>Écris-la avant de couper pour le Nouvel An. Ta reprise commencera sans chercher par où.</p>"),
   cta("Tu la testes à la rentrée&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Mercredi 30/12 — sauge, Juste dose, check-list (règle nommée + douleur TPE : les clients énergivores)
P(id="g04", slug="2026-12-30_client-qui-te-coute", date="2026-12-30T18:00:00", theme="sauge", pilier="Juste dose",
  title="Ce client qui te coûte plus qu'il ne rapporte",
  text="La règle des 80/20 marche dans les deux sens : quelques clients font l'essentiel de ton chiffre, et quelques-uns prennent l'essentiel de ton énergie. 4 signes qu'un client te coûte plus qu'il ne rapporte. Tu as un client comme ça ? Oui ou non ?\n\n#clients #pareto " + H,
  slides=[cover("4 signes qu'un client te coûte plus qu'il ne rapporte", "La règle des 80/20, côté énergie."),
   s(f"<div class='big'>80/20</div><p>Une petite part de tes clients fait souvent l'essentiel de ton chiffre. Une autre prend l'essentiel de ton énergie.</p><div class='src'>{PARETO}</div>"),
   num(1, "Tu soupires quand son nom s'affiche.", "Avant même de savoir ce qu'il veut."),
   num(2, "Il négocie chaque facture.", "Et paie la dernière en retard."),
   num(3, "Il appelle le soir ou le week-end.", "Pour des «&nbsp;urgences&nbsp;» qui n'en sont pas."),
   num(4, "Ses demandes décalent tes autres clients.", "Ceux qui, eux, te font grandir."),
   s("<h2>Garder, recadrer ou laisser partir.</h2><p class='it'>En 2027, c'est toi qui choisis.</p>"),
   cta("Tu as un client comme ça&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

os.makedirs(f"{W}/specs", exist_ok=True)
only = set(sys.argv[2:])
for p in posts:
    if only and p["id"] not in only: continue
    f = f"{W}/specs/{p['id']}.json"
    json.dump({"theme": p["theme"], "slides": p["slides"]}, open(f, "w"), ensure_ascii=False)
    subprocess.run(["python3", "-I", R, f, f"{W}/out/{p['id']}"], check=True)
json.dump([{k: p[k] for k in ("id", "slug", "date", "theme", "pilier", "title", "text")} | {"n": len(p["slides"])} for p in posts],
          open(f"{W}/posts.json", "w"), ensure_ascii=False, indent=1)
print("done")
