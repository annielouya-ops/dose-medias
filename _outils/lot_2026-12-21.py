"""Lot du 21 décembre 2026 : première semaine de janvier 2027 (forfait gratuit Metricool, 20 publications par mois, quota remis à zéro).
Usage : python3 lot_2026-12-21.py <dossier_de_travail> [ids...]
Rend chaque post en 1080x1920 (TikTok, out/<id>) et en 1080x1350 (Instagram 4:5, out_ig/<id>).
Décembre est plein (20/20, dernier post 30/12). Ce lot couvre du lundi 4 au vendredi 8/1 à 18 h.
Rotation après 28/12 crème, 29/12 marine, 30/12 sauge : crème -> marine -> sauge -> crème -> marine.
 4/1 crème h01 | 5/1 marine h02 | 6/1 sauge h03 | 7/1 crème h04 | 8/1 marine h05
Vote du 21/12 : option 1 (rentrée) le 4/1, option 2 (mails) le 7/1 : les deux sortent la première semaine, quel que soit le gagnant.
"""
import json, subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__))
R, RIG = os.path.join(D, "render.py"), os.path.join(D, "render_ig.py")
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
BDF = "Rapport 2025 de l'Observatoire des délais de paiement, Banque de France, septembre 2026"
MCK = "McKinsey Global Institute, «&nbsp;The social economy&nbsp;», juillet 2012"
BURK = "Oliver Burkeman, newsletter «&nbsp;The Imperfectionist&nbsp;», rapporté par Inc., mars 2022"

posts = []
P = lambda **k: posts.append(k)

# Lundi 4/1 — crème, Coulisses + Juste dose : option 1 du vote du 21/12
P(id="h01", slug="2027-01-04_rentree-sans-te-noyer", date="2027-01-04T18:00:00", theme="creme", pilier="Coulisses / Juste dose",
  title="Ta rentrée de janvier sans te noyer",
  text="Ta rentrée de janvier sans te noyer : 4 petites doses pour ta première semaine, avant que la to-do ne reprenne le pouvoir. Ta rentrée : A (à fond dès lundi) ou B (en douceur) ?\n\n#rentree #organisation " + H,
  slides=[cover("Ta rentrée de janvier sans te noyer", "4 petites doses pour ta première semaine.", "Le sujet du vote"),
   num(1, "Ton premier matin&nbsp;: ta liste, pas tes mails.", "30 minutes pour relire tes 3 priorités avant d'ouvrir la boîte de réception."),
   num(2, "Bloque une demi-journée sans rendez-vous.", "Dès la première semaine. C'est là que tu avanceras vraiment."),
   num(3, "Appelle d'abord 3 clients clés.", "Un vrai «&nbsp;bonne année&nbsp;», avant les relances et les devis."),
   num(4, "Fixe ton heure de fin dès lundi.", "Ce que tu acceptes la première semaine devient la règle de l'année."),
   s("<h2>La première semaine donne le ton.</h2><p class='it'>Pas besoin de tout rattraper. Juste de reprendre à la bonne dose.</p>"),
   cta("Ta rentrée&nbsp;: A ou B&nbsp;?", "A = à fond dès lundi.<br>B = en douceur.<br>Écris A ou B en commentaire." + ABO)])

# Mardi 5/1 — marine, Dose de réalité : idée reçue + chiffre fort (format gagnant), douleur TPE : trésorerie
P(id="h02", slug="2027-01-05_relancer-un-client", date="2027-01-05T18:00:00", theme="marine", pilier="Dose de réalité",
  title="Relancer un client, ça fait mauvais genre ?",
  text="« Relancer un client, ça fait mauvais genre. » Pendant ce temps, c'est ta trésorerie qui finance ses retards : 13,4 jours de retard moyen en France fin 2025. 3 doses pour relancer sans gêne en 2027. Tu as une facture en retard en ce moment ? Oui ou non ?\n\n#tresorerie #facturation " + H,
  slides=[cover("«&nbsp;Relancer un client, ça fait mauvais genre.&nbsp;»", "Et si c'était ta trésorerie qui payait la politesse&nbsp;?", "Dose de réalité"),
   s(f"<div class='big'>13,4</div><p>jours de retard de paiement en moyenne en France, fin 2025.</p><div class='src'>{BDF}</div>"),
   s(f"<div class='big'>1 sur 2</div><p>Plus d'une grande entreprise sur deux paie encore ses fournisseurs au-delà du délai légal.</p><div class='src'>{BDF}</div>"),
   s("<h2>Une facture en retard,</h2><p class='it'>c'est toi qui fais crédit à ton client. Sans intérêts, et sans l'avoir décidé.</p>"),
   s("<div class='kicker'>3 doses pour 2027</div><ul><li>Écris tes conditions de paiement et tes pénalités sur chaque facture.</li><li>Relance dès le lendemain de l'échéance&nbsp;: un mail court, sans t'excuser.</li><li>Cale tes relances dans ton agenda&nbsp;: J+1, J+8, J+15.</li></ul>"),
   s("<h2>Relancer, ce n'est pas réclamer.</h2><p class='it'>C'est tenir ta boîte debout.</p>"),
   cta("Tu as une facture en retard en ce moment&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Mercredi 6/1 — sauge, Énergie du dirigeant : check-list de signes (format gagnant)
P(id="h03", slug="2027-01-06_repris-trop-vite", date="2027-01-06T18:00:00", theme="sauge", pilier="Énergie du dirigeant",
  title="4 signes que tu as repris trop vite",
  text="Trois jours après la reprise, tu as déjà l'impression de ne jamais être parti ? 4 signes que tu as repris trop vite, et la petite dose pour freiner. Tu en coches au moins 1 ? Oui ou non ?\n\n#energie #rentree " + H,
  slides=[cover("4 signes que tu as repris trop vite", "Trois jours après la rentrée, déjà comme en décembre&nbsp;?", "Énergie du dirigeant"),
   num(1, "Ta to-do est pleine dès le 2e jour.", "Comme si tu n'avais jamais coupé."),
   num(2, "Tu as déjà sauté un déjeuner.", "«&nbsp;Juste cette semaine, le temps de rattraper.&nbsp;»"),
   num(3, "Tes bonnes résolutions de rythme ont tenu 48 heures.", "L'heure de fin, la pause, le soir sans écran."),
   num(4, "Le soir, tu rouvres l'ordi «&nbsp;juste 5 minutes&nbsp;».", "Et il est 22 h."),
   s("<h2>La petite dose&nbsp;:</h2><p class='it'>choisis UNE seule résolution de rythme et protège-la jusqu'à fin janvier. Une seule.</p>"),
   cta("Tu en coches au moins 1&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Jeudi 7/1 — crème, Juste dose : option 2 du vote du 21/12
P(id="h04", slug="2027-01-07_mails-en-30-minutes", date="2027-01-07T18:00:00", theme="creme", pilier="Juste dose",
  title="Tes mails en 30 minutes par jour",
  text="Tes mails en 30 minutes par jour ? Les cadres passeraient 28 % de leur semaine à gérer leurs e-mails. 4 étapes pour reprendre la main sur ta boîte. Tu ouvres tes mails avant 9 h ? Oui ou non ?\n\n#mails #productivite " + H,
  slides=[cover("Tes mails en 30 minutes par jour", "4 étapes pour que ta boîte arrête de diriger ta journée.", "Le sujet du vote"),
   s(f"<div class='big'>28&nbsp;%</div><p>de la semaine de travail des cadres passe dans la gestion des e-mails.</p><div class='src'>{MCK}</div>"),
   num(1, "Deux créneaux de 15 minutes.", "Par exemple 11 h et 16 h. Notifications coupées le reste du temps."),
   num(2, "Chaque mail, une seule décision.", "Je réponds tout de suite, je planifie, je délègue ou je supprime."),
   num(3, "Des réponses types pour les questions qui reviennent.", "Tarifs, délais, disponibilités&nbsp;: écris-les une fois."),
   num(4, "Désabonne-toi de 3 newsletters par jour.", "En une semaine, ta boîte respire."),
   s("<h2>30 minutes, c'est un cap, pas une règle.</h2><p class='it'>L'important, c'est que ce soit toi qui choisisses quand.</p>"),
   cta("Tu ouvres tes mails avant 9 h&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Vendredi 8/1 — marine, Juste dose : méthode nommée (Pomodoro, 1-3-5, grenouille = meilleurs scores)
P(id="h05", slug="2027-01-08_methode-3-3-3", date="2027-01-08T18:00:00", theme="marine", pilier="Juste dose",
  title="La méthode 3-3-3",
  text="3 heures, 3 tâches, 3 entretiens : la méthode 3-3-3 d'Oliver Burkeman pour une journée qui avance sans déborder. Tu tiendrais 3 heures sur un seul projet ? Oui ou non ?\n\n#productivite #organisation " + H,
  slides=[cover("La méthode 3&#8209;3&#8209;3", "Une journée qui avance, sans déborder."),
   s(f"<div class='kicker'>D'où elle vient</div><h2>Oliver Burkeman, auteur de «&nbsp;Four Thousand Weeks&nbsp;».</h2><p class='it'>Il la partage dans sa newsletter&nbsp;: une règle simple pour ne plus courir après sa to-do.</p><div class='src'>{BURK}</div>"),
   num(1, "3 heures sur ton projet le plus important.", "Avec un objectif précis pour la journée. Tôt, avant le reste."),
   num(2, "3 tâches courtes.", "Les petites urgences, ou celles que tu repousses depuis des jours."),
   num(3, "3 activités d'entretien.", "Ce qui fait tourner la boîte et la vie&nbsp;: tes mails, ta compta, ton corps."),
   s("<h2>Et le reste&nbsp;?</h2><p class='it'>Ce n'est pas pour aujourd'hui. Et c'est très bien comme ça.</p>"),
   cta("Tu tiendrais 3 heures sur un seul projet&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

os.makedirs(f"{W}/specs", exist_ok=True)
only = set(sys.argv[2:])
for p in posts:
    if only and p["id"] not in only: continue
    f = f"{W}/specs/{p['id']}.json"
    json.dump({"theme": p["theme"], "slides": p["slides"]}, open(f, "w"), ensure_ascii=False)
    subprocess.run(["python3", "-I", R, f, f"{W}/out/{p['id']}"], check=True)
    subprocess.run(["python3", "-I", RIG, f, f"{W}/out_ig/{p['id']}"], check=True)
json.dump([{k: p[k] for k in ("id", "slug", "date", "theme", "pilier", "title", "text")} | {"n": len(p["slides"])} for p in posts],
          open(f"{W}/posts.json", "w"), ensure_ascii=False, indent=1)
print("done")
