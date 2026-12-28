"""Lot du 28 décembre 2026 : semaine du 11 au 15 janvier 2027 (rythme validé par Annie : 1 carrousel par jour, lundi-vendredi 18 h).
Usage : python3 lot_2026-12-28.py <dossier_de_travail> [ids...]
Rend chaque post en 1080x1920 (TikTok, out/<id>) et en 1080x1350 (Instagram 4:5, out_ig/<id>).
La semaine du 29/12 au 4/01 est déjà programmée (29, 30/12, 4/01 ; rien le 31/12 et le 1er/01, fêtes). Ce lot couvre du lundi 11 au vendredi 15/01.
Rotation après 4/1 crème, 5/1 marine, 6/1 sauge, 7/1 crème, 8/1 marine : sauge -> crème -> marine -> sauge -> crème.
 11/1 sauge i01 | 12/1 crème i02 | 13/1 marine i03 | 14/1 sauge i04 | 15/1 crème i05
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
MMA = "Baromètre Fondation MMA / Bpifrance Le Lab, juin 2025 (1&nbsp;515 dirigeants de TPE, PME et ETI)"
CBS = "Bellezza, Paharia et Keinan, «&nbsp;Conspicuous Consumption of Time&nbsp;», Journal of Consumer Research, 2017"
NEWPORT = "Cal Newport, «&nbsp;Deep Work&nbsp;» (2016)"
WELCH = "Suzy Welch, «&nbsp;10-10-10&nbsp;» (2009)"

posts = []
P = lambda **k: posts.append(k)

# Lundi 11/1 — sauge, Énergie du dirigeant : check-list de signes (format gagnant : « 4 signes que tu tiens au mental » = 507 vues)
P(id="i01", slug="2027-01-11_decider-a-bout-de-batterie", date="2027-01-11T18:00:00", theme="sauge", pilier="Énergie du dirigeant",
  title="4 signes que tu décides à bout de batterie",
  text="48 % des dirigeants déclarent des troubles du sommeil. Et c'est souvent le soir, fatigué, qu'on prend les décisions qui engagent la boîte. 4 signes que tu décides à bout de batterie. Tu en coches au moins 1 ? Oui ou non ?\n\n#energie #decision " + H,
  slides=[cover("4 signes que tu décides à bout de batterie", "Une décision prise fatigué coûte souvent plus cher qu'elle n'en a l'air.", "Énergie du dirigeant"),
   s(f"<div class='big'>48&nbsp;%</div><p>des dirigeants déclarent des troubles du sommeil.</p><div class='src'>{MMA}</div>"),
   num(1, "Tu dis oui pour avoir la paix.", "Le devis bradé, le délai impossible, la réunion de trop."),
   num(2, "Tu repousses les petites décisions.", "Et elles s'empilent jusqu'à peser plus lourd que les grandes."),
   num(3, "Tu réponds aux mails sensibles après 21 h.", "Le ton part plus vite que prévu."),
   num(4, "Le lendemain, tu regrettes.", "«&nbsp;Qu'est-ce qui m'a pris&nbsp;?&nbsp;»"),
   s("<h2>La petite dose&nbsp;:</h2><p class='it'>les décisions qui engagent ta boîte se prennent le matin. Le soir, tu notes. Tu tranches demain.</p>"),
   cta("Tu en coches au moins 1&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Mardi 12/1 — crème, Dose de réalité : idée reçue provocante + étude (format qui sort du plafond)
P(id="i02", slug="2027-01-12_deborde-donc-important", date="2027-01-12T18:00:00", theme="creme", pilier="Dose de réalité",
  title="Débordé = important ?",
  text="« Je suis débordé. » On le dit presque avec fierté. Des chercheurs de Columbia l'ont montré : être toujours occupé est devenu un signe de statut. Mais un agenda plein, ce n'est pas une boîte qui avance. Quand on te demande comment ça va, tu réponds « débordé » ? Oui ou non ?\n\n#ideesrecues #organisation " + H,
  slides=[cover("«&nbsp;Je suis débordé.&nbsp;»", "On le dit presque avec fierté. Et si c'était un piège&nbsp;?", "Dose de réalité"),
   s(f"<div class='kicker'>Ce que dit la recherche</div><h2>Être toujours occupé est devenu un signe de statut.</h2><p class='it'>Plus quelqu'un se dit débordé, plus on le perçoit comme important et recherché.</p><div class='src'>{CBS}</div>"),
   s("<h2>Alors on remplit.</h2><p class='it'>Un rendez-vous de plus, une réponse dans la minute, un dimanche «&nbsp;juste pour avancer&nbsp;».</p>"),
   s("<h2>Mais occupé ne veut pas dire utile.</h2><p class='it'>Un agenda plein peut cacher une semaine où rien d'important n'a avancé.</p>"),
   s("<div class='kicker'>La petite dose</div><ul><li>Ce soir, entoure dans ton agenda ce qui a vraiment fait avancer ta boîte.</li><li>Compte le reste.</li><li>Demain, protège un créneau pour ce qui compte.</li></ul>"),
   s("<h2>Ta valeur ne se mesure pas</h2><p class='it'>au nombre de cases remplies dans ton agenda.</p>"),
   cta("Tu réponds «&nbsp;débordé&nbsp;» quand on te demande comment ça va&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Mercredi 13/1 — marine, Juste dose : méthode nommée (Pomodoro 1 078 vues, 1-3-5, grenouille = meilleurs scores)
P(id="i03", slug="2027-01-13_time-blocking", date="2027-01-13T18:00:00", theme="marine", pilier="Juste dose",
  title="Le time blocking en 4 étapes",
  text="Ta to-do te dit quoi faire. Ton agenda te dit quand. Le time blocking, popularisé par Cal Newport : chaque tâche importante reçoit un créneau, comme un rendez-vous client. 4 étapes pour l'essayer cette semaine. Tu bloques déjà des créneaux pour toi ? Oui ou non ?\n\n#productivite #agenda " + H,
  slides=[cover("Le time blocking en 4&nbsp;étapes", "Ta to-do dit quoi faire. Ton agenda dit quand."),
   s(f"<div class='kicker'>D'où il vient</div><h2>Une méthode popularisée par Cal Newport.</h2><p class='it'>L'idée&nbsp;: chaque minute de ta journée de travail a une place décidée à l'avance.</p><div class='src'>{NEWPORT}</div>"),
   num(1, "La veille, découpe ta journée en blocs.", "30 minutes minimum. Rendez-vous, projets, mails, pauses&nbsp;: tout a sa case."),
   num(2, "Ta tâche la plus importante prend le premier bloc.", "Avant les mails, avant les appels."),
   num(3, "Un bloc = une seule chose.", "Notifications coupées. Si une urgence tombe, note-la pour le bloc suivant."),
   num(4, "La journée dérape&nbsp;? Redessine les blocs.", "Le but n'est pas de tenir le plan à la minute, c'est de choisir."),
   s("<h2>Une tâche sans créneau</h2><p class='it'>reste une intention. Une tâche bloquée devient un rendez-vous avec toi.</p>"),
   cta("Tu bloques déjà des créneaux pour toi&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Jeudi 14/1 — sauge, Juste dose (auto-questionnement) : méthode nommée pour décider
P(id="i04", slug="2027-01-14_regle-10-10-10", date="2027-01-14T18:00:00", theme="sauge", pilier="Juste dose",
  title="La règle du 10-10-10",
  text="Une décision te tourne dans la tête ? La règle du 10-10-10 de Suzy Welch : 3 questions pour décider sans te laisser dicter ta réponse par l'urgence du moment. Tu as une décision en attente en ce moment ? Oui ou non ?\n\n#decision #organisation " + H,
  slides=[cover("La règle du 10&#8209;10&#8209;10", "3 questions pour décider sans subir l'urgence."),
   s(f"<div class='kicker'>D'où elle vient</div><h2>Suzy Welch, journaliste et autrice.</h2><p class='it'>Elle en a fait un livre&nbsp;: une méthode simple pour prendre du recul avant de trancher.</p><div class='src'>{WELCH}</div>"),
   num(1, "Dans 10 minutes&nbsp;?", "Qu'est-ce que je ressentirai juste après avoir décidé&nbsp;?"),
   num(2, "Dans 10 mois&nbsp;?", "Quelles conséquences pour ma boîte, mes clients, mon rythme&nbsp;?"),
   num(3, "Dans 10 ans&nbsp;?", "Est-ce que cette décision comptera encore&nbsp;? Dans quel sens&nbsp;?"),
   s("<h2>Exemple&nbsp;: ce client qui veut tout pour hier.</h2><p class='it'>Dire non, dans 10 minutes, c'est inconfortable. Dans 10 mois, c'est peut-être ton meilleur choix.</p>"),
   s("<h2>L'urgence parle fort.</h2><p class='it'>Le 10-10-10 donne la parole à la suite.</p>"),
   cta("Tu as une décision en attente en ce moment&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Vendredi 15/1 — crème, Coulisses : vote avec conséquence (format qui fait le plus de vues : 989, 717, 477)
P(id="i05", slug="2027-01-15_vote-sujet-de-janvier", date="2027-01-15T18:00:00", theme="creme", pilier="Coulisses",
  title="Le prochain sujet, c'est toi qui choisis",
  text="Coulisses : le prochain sujet, c'est toi qui le choisis. 1 = dire non à un client sans le perdre. 2 = ta pause de midi, la vraie. Écris 1 ou 2 en commentaire : le gagnant sort la semaine prochaine.\n\n#coulisses #vote " + H,
  slides=[cover("Le prochain sujet, c'est toi qui choisis", "Deux sujets. Un seul sort la semaine prochaine.", "Coulisses"),
   s("<h2>Ici, on prépare DOSE avec toi.</h2><p class='it'>Chaque semaine, on regarde ce qui t'aide vraiment. Cette fois, c'est toi qui décides.</p>"),
   s("<div class='num'>1</div><h2>Dire non à un client sans le perdre.</h2><p class='it'>Les mots pour refuser une demande, un délai ou une remise, et garder la relation.</p>"),
   s("<div class='num'>2</div><h2>Ta pause de midi, la vraie.</h2><p class='it'>Pas un sandwich devant l'écran. Ce qui change vraiment ton après-midi.</p>"),
   s("<h2>Le gagnant sort la semaine prochaine.</h2><p class='it'>Une voix suffit pour faire pencher la balance.</p>"),
   cta("1 ou 2&nbsp;?", "Écris ton chiffre en commentaire." + ABO)])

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
