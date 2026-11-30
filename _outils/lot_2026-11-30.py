"""Lot du 30 novembre 2026 (forfait gratuit Metricool, 1 carrousel par jour ouvré à 18 h).
Usage : python3 lot_2026-11-30.py <dossier_de_travail> [ids...]
Les 1er-8/12 sont déjà programmés (6 posts). Ce lot couvre le 9 au 15/12 (5 posts, 11/20 en décembre).
Rotation après 7/12 sauge puis 8/12 crème : marine -> sauge -> crème -> marine -> sauge.
 9/12 marine e01 | 10/12 sauge e02 (vote option 1) | 11/12 crème e03 | 14/12 marine e04 | 15/12 sauge e05 (vote option 2)
SI L'OPTION 2 GAGNE LE VOTE DU 3/12 : échanger les dates de e02 et e05 (même couleur sauge, la rotation tient).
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
DIG = "Enquête Flashs pour Digitiz.fr, mai-juin 2024 (1 204 dirigeants et freelances)"
INSV = "INSV / OpinionWay, décembre 2025 (1 006 personnes de 18 à 65 ans), 26e Journée du sommeil, mars 2026"
MUSE = "Règle popularisée par Alex Cavoulacos, cofondatrice de The Muse"
GS = "Gollwitzer &amp; Sheeran, Advances in Experimental Social Psychology, 2006"

posts = []
P = lambda **k: posts.append(k)

# Mercredi 9/12 — marine, Dose de réalité (déclinaison du meilleur post : « Un vrai patron ne s'arrête jamais ? »)
P(id="e01", slug="2026-12-09_vrai-patron-ne-decroche-jamais", date="2026-12-09T18:00:00", theme="marine", pilier="Dose de réalité",
  title="Un vrai patron ne décroche jamais ?",
  text="« Si je décroche à Noël, tout s'écroule. » 85 % des entrepreneurs emportent leur ordinateur en vacances. Et si décrocher se préparait, au lieu de se subir ? Cette année, ton ordi part en vacances avec toi ? Oui ou non ?\n\n#vacances #deconnexion " + H,
  slides=[cover("Un vrai patron ne décroche jamais&nbsp;?", "«&nbsp;Si je coupe à Noël, tout s'écroule.&nbsp;»", "Dose de réalité"),
   s(f"<div class='big'>85&nbsp;%</div><p>des entrepreneurs emportent leur ordinateur en vacances. 56&nbsp;% systématiquement.</p><div class='src'>{DIG}</div>"),
   s(f"<div class='big'>80&nbsp;%</div><p>gardent leurs notifications de mails activées pendant leurs congés.</p><div class='src'>{DIG}</div>"),
   s("<h2>Le problème n'est pas de décrocher.</h2><p class='it'>C'est de décrocher sans l'avoir préparé.</p>"),
   s("<div class='kicker'>3 décisions avant Noël</div><ul><li>Qui répond à ta place&nbsp;?</li><li>Qu'est-ce qui peut attendre janvier&nbsp;?</li><li>Quand, et combien de temps, tu regardes tes mails&nbsp;?</li></ul>"),
   s("<h2>Une boîte qui tient une semaine sans toi, ça se construit.</h2><p class='it'>Et ça commence par une vraie coupure.</p>"),
   cta("Ton ordi part en vacances avec toi&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Jeudi 10/12 — sauge, Énergie du dirigeant, sujet du vote du 3/12 (option 1)
P(id="e02", slug="2026-12-10_telephone-le-soir", date="2026-12-10T18:00:00", theme="sauge", pilier="Énergie du dirigeant",
  title="Ton téléphone, le soir",
  text="Le sujet du vote de jeudi dernier : ton téléphone, le soir. 58 % des 18-65 ans dorment avec leur smartphone allumé dans la chambre. 4 réglages pour arrêter de « juste vérifier » tes messages à 22 h. Ton téléphone dort dans ta chambre ? Oui ou non ?\n\n#deconnexion #energie " + H,
  slides=[cover("Ton téléphone, le soir.", "Comment arrêter de «&nbsp;juste vérifier&nbsp;» tes messages à 22&nbsp;h.", "Le sujet du vote"),
   s(f"<div class='big'>58&nbsp;%</div><p>des 18-65 ans dorment avec leur smartphone allumé dans la chambre.</p><div class='src'>{INSV}</div>"),
   num(1, "Fixe ton heure de fin de messages.", "21&nbsp;h, par exemple. Après, ce qui arrive attend demain."),
   num(2, "Programme le mode «&nbsp;Ne pas déranger&nbsp;».", "Tous les soirs à la même heure. Tu n'as plus à y penser."),
   num(3, "Fais dormir ton téléphone hors de ta chambre.", "Un vieux réveil fait très bien le travail."),
   num(4, "Prépare la réponse, envoie-la demain.", "Une note pour ne pas oublier, sans ouvrir la conversation."),
   cta("Ton téléphone dort dans ta chambre&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Vendredi 11/12 — crème, Coulisses, teasing du lancement
P(id="e03", slug="2026-12-11_3-indices", date="2026-12-11T18:00:00", theme="creme", pilier="Coulisses",
  title="3 indices sur ce qui se prépare",
  text="Coulisses : DOSE se prépare, et on ne te dit pas tout. Voici 3 indices. Tu veux le 4e ? Écris oui ou non en commentaire, et abonne-toi pour suivre le lancement.\n\n#coulisses #lancement " + H,
  slides=[cover("3 indices sur ce qui se prépare", "On ne te dit pas tout. Pas encore.", "Coulisses"),
   s("<h2>DOSE, c'est une méthode pour entreprendre sans s'épuiser.</h2><p class='it'>Le reste&nbsp;? Quelques indices.</p>"),
   num(1, "C'est pensé pour les dirigeants de TPE.", "Pas pour les grands groupes. Pour ceux qui portent tout."),
   num(2, "Ça ne te demandera pas d'heures en plus.", "L'idée, c'est justement d'en reprendre."),
   num(3, "Ça part de toi.", "Ton énergie, ta semaine, tes limites. Pas d'une recette toute faite."),
   s("<h2>Le 4<sup>e</sup> indice arrive bientôt.</h2><p class='it'>Si tu le demandes.</p>"),
   cta("Tu veux le 4<sup>e</sup> indice&nbsp;?", "Écris oui ou non en commentaire.<br>Et abonne-toi pour suivre le lancement.")])

# Lundi 14/12 — marine, Juste dose, méthode nommée
P(id="e04", slug="2026-12-14_regle-1-3-5", date="2026-12-14T18:00:00", theme="marine", pilier="Juste dose",
  title="La règle du 1-3-5",
  text="Ta to-do déborde dès le lundi ? La règle du 1-3-5 : chaque jour, 1 grosse tâche, 3 moyennes, 5 petites. Pas une de plus. Ta to-do d'aujourd'hui tient en 9 lignes ? Oui ou non ?\n\n#organisation #productivite " + H,
  slides=[cover("La règle du 1&#8209;3&#8209;5", "9 tâches par jour. Pas une de plus."),
   s(f"<h2>Une to-do sans limite n'est pas un plan.</h2><p class='it'>C'est une liste de reproches.</p><div class='src'>{MUSE}</div>"),
   s("<div class='big'>1</div><h2>grosse tâche.</h2><p class='it'>Celle qui fera vraiment avancer ta boîte aujourd'hui.</p>"),
   s("<div class='big'>3</div><h2>tâches moyennes.</h2><p class='it'>Un devis, un appel important, une relance clé.</p>"),
   s("<div class='big'>5</div><h2>petites tâches.</h2><p class='it'>Les mails, une facture, un rendez-vous à caler.</p>"),
   s("<h2>Le reste attend demain.</h2><p>Et si une urgence arrive, elle prend la place d'une autre. Elle ne s'ajoute pas.</p>"),
   cta("Ta to-do tient en 9&nbsp;lignes&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Mardi 15/12 — sauge, Juste dose, sujet du vote du 3/12 (option 2)
P(id="e05", slug="2026-12-15_ta-semaine-en-15-minutes", date="2026-12-15T18:00:00", theme="sauge", pilier="Juste dose",
  title="Ta semaine en 15 minutes",
  text="L'autre sujet du vote : préparer ta semaine en 15 minutes. Décider à l'avance quand, où et comment tu vas agir aide à passer à l'action. 4 questions, un carnet, avant d'ouvrir tes mails. Tu prépares ta semaine avant de la commencer ? Oui ou non ?\n\n#organisation #planification " + H,
  slides=[cover("Ta semaine en 15 minutes", "Le rituel pour savoir où tu vas avant d'ouvrir tes mails.", "Le sujet du vote"),
   s(f"<h2>Décider à l'avance quand, où et comment agir aide nettement à passer à l'action.</h2><p class='it'>C'est la conclusion d'une synthèse de 94 études.</p><div class='src'>{GS}</div>"),
   num(1, "Qu'est-ce qui a avancé la semaine dernière&nbsp;?", "2 minutes. Pour partir de ce qui marche."),
   num(2, "Quelles sont mes 3 priorités&nbsp;?", "Pas 10. Celles qui comptent vraiment pour ta boîte."),
   num(3, "Quand je les fais&nbsp;?", "Un jour, une heure, dans ton agenda. Sinon, ça n'existe pas."),
   num(4, "Quel sera le piège de la semaine&nbsp;?", "Le client difficile, la réunion qui déborde. Prévu, il pèse moins."),
   cta("Tu prépares ta semaine avant de la commencer&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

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
