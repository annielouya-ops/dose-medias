"""Lot du 7 décembre 2026 (forfait gratuit Metricool, 1 carrousel par jour ouvré à 18 h).
Usage : python3 lot_2026-12-07.py <dossier_de_travail> [ids...]
Les 1er-15/12 sont déjà programmés (11 posts). Ce lot couvre le 16 au 22/12 (5 posts, 16/20 en décembre).
Rotation après 14/12 marine puis 15/12 sauge : crème -> marine -> sauge -> crème -> marine.
 16/12 crème f01 | 17/12 marine f02 | 18/12 sauge f03 | 21/12 crème f04 (vote) | 22/12 marine f05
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
TRACY = "Brian Tracy, «&nbsp;Eat That Frog!&nbsp;», 2001"
AMA = "Teresa Amabile &amp; Steven Kramer, «&nbsp;The Progress Principle&nbsp;», Harvard Business Review Press, 2011"
OSC = "Oscarsson et al., PLOS ONE, 2020 (1 066 participants suivis pendant un an)"

posts = []
P = lambda **k: posts.append(k)

# Mercredi 16/12 — crème, Dose de réalité (idée reçue provocante + chiffre fort, format gagnant)
P(id="f01", slug="2026-12-16_je-me-reposerai-en-janvier", date="2026-12-16T18:00:00", theme="creme", pilier="Dose de réalité",
  title="Je me reposerai en janvier ?",
  text="« Je me reposerai en janvier. » Tu te l'étais déjà dit l'an dernier ? 71 % des dirigeants dorment moins de 7 heures par nuit en semaine. Le repos ne se met pas de côté pour plus tard : il se prend en petites doses, dès cette semaine. Tu te dis aussi « je me reposerai en janvier » ? Oui ou non ?\n\n#repos #energie " + H,
  slides=[cover("«&nbsp;Je me reposerai en janvier.&nbsp;»", "Tu te l'étais déjà dit l'an dernier&nbsp;?", "Dose de réalité"),
   s(f"<div class='big'>71&nbsp;%</div><p>des dirigeants dorment moins de 7&nbsp;heures par nuit en semaine.</p><div class='src'>{MMA}</div>"),
   s(f"<div class='big'>48&nbsp;%</div><p>déclarent des troubles du sommeil. Autant que d'anxiété.</p><div class='src'>{MMA}</div>"),
   s("<h2>Janvier arrive toujours avec ses urgences.</h2><p class='it'>Le repos reporté, lui, n'arrive jamais.</p>"),
   s("<div class='kicker'>3 petites doses, dès cette semaine</div><ul><li>Une soirée sans écran de travail.</li><li>Une pause déjeuner loin de ton bureau.</li><li>Une matinée sans rendez-vous avant 10&nbsp;h.</li></ul>"),
   s("<h2>Le repos n'est pas une récompense.</h2><p class='it'>C'est ce qui te permet de tenir jusqu'à la prochaine.</p>"),
   cta("Tu te dis aussi «&nbsp;je me reposerai en janvier&nbsp;»&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Jeudi 17/12 — marine, Juste dose, méthode nommée
P(id="f02", slug="2026-12-17_mange-ta-grenouille", date="2026-12-17T18:00:00", theme="marine", pilier="Juste dose",
  title="Mange ta grenouille",
  text="Cette tâche que tu repousses depuis 3 jours ? C'est ta grenouille. La méthode « Eat That Frog! » de Brian Tracy : la faire en premier, avant tes mails. 4 étapes pour l'appliquer demain matin. Tu as une grenouille qui t'attend ? Oui ou non ?\n\n#productivite #procrastination " + H,
  slides=[cover("Mange ta grenouille.", "La tâche que tu repousses&nbsp;? Fais-la en premier."),
   s(f"<h2>Ta grenouille, c'est la tâche que tu repousses depuis des jours.</h2><p class='it'>La plus importante. Souvent la moins agréable.</p><div class='src'>{TRACY}</div>"),
   num(1, "Choisis-la la veille.", "Une seule. Celle qui ferait vraiment avancer ta boîte."),
   num(2, "Fais-la avant tes mails.", "Les mails, c'est la to-do des autres. La grenouille, c'est la tienne."),
   num(3, "Découpe-la si elle est trop grosse.", "«&nbsp;Finir le devis&nbsp;» devient «&nbsp;chiffrer la partie 1&nbsp;»."),
   num(4, "Ne la lâche pas avant d'avoir fini.", "Ou au moins avancé d'un vrai pas. Le reste de ta journée sera plus léger."),
   cta("Tu as une grenouille qui t'attend demain&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Vendredi 18/12 — sauge, Énergie du dirigeant, check-list de signes (format gagnant)
P(id="f03", slug="2026-12-18_feter-tes-victoires", date="2026-12-18T18:00:00", theme="sauge", pilier="Énergie du dirigeant",
  title="Tu oublies de fêter tes victoires ?",
  text="Une étude de Harvard sur 12 000 journaux de bord : avancer dans un travail qui compte, c'est ce qui marque le plus les meilleures journées. Encore faut-il le voir. 4 signes que tu oublies de fêter tes victoires. Tu en coches au moins 1 ? Oui ou non ?\n\n#motivation #findannee " + H,
  slides=[cover("4 signes que tu oublies de fêter tes victoires", "Et pourquoi ça vide ta batterie.", "Énergie du dirigeant"),
   s(f"<div class='big'>12&nbsp;000</div><p>journaux de bord analysés&nbsp;: avancer dans un travail qui compte, c'est ce qui marque le plus les meilleures journées.</p><div class='src'>{AMA}</div>"),
   num(1, "Un contrat signé&nbsp;? Tu passes au suivant.", "Sans même le dire à quelqu'un."),
   num(2, "Ta to-do ne garde que ce qui reste.", "Jamais ce qui est fait."),
   num(3, "Ton bilan de l'année tient en un mot&nbsp;: «&nbsp;pas assez&nbsp;».", "Alors que ta boîte est toujours là."),
   num(4, "Tu remercies ton équipe, jamais toi.", "Toi aussi, tu as fait le travail."),
   cta("Tu en coches au moins 1&nbsp;?", "Réponds oui ou non en commentaire." + ABO)])

# Lundi 21/12 — crème, Coulisses, vote avec conséquence (le vote du 3/12 a fait 717 vues, 2e meilleur score)
P(id="f04", slug="2026-12-21_premier-sujet-2027", date="2026-12-21T18:00:00", theme="creme", pilier="Coulisses",
  title="Le 1er sujet de 2027, c'est toi qui choisis",
  text="Coulisses : le premier sujet de 2027, c'est toi qui le choisis. 1 = ta rentrée de janvier sans te noyer. 2 = tes mails en 30 minutes par jour. Écris 1 ou 2 en commentaire : le gagnant sort la première semaine de janvier.\n\n#coulisses #vote " + H,
  slides=[cover("Le 1<sup>er</sup> sujet de 2027, c'est toi qui le choisis.", "Ton vote décide de ce qui sort en janvier.", "Coulisses"),
   s("<h2>Chez DOSE, on prépare 2027.</h2><p class='it'>Et le premier sujet de l'année, on te le laisse.</p>"),
   s("<div class='big'>1</div><h2>Ta rentrée de janvier sans te noyer.</h2><p class='it'>Reprendre après les fêtes sans tout vouloir rattraper en 3 jours.</p>"),
   s("<div class='big'>2</div><h2>Tes mails en 30 minutes par jour.</h2><p class='it'>Arrêter de vivre dans ta boîte de réception.</p>"),
   s("<h2>Le sujet gagnant sort la première semaine de janvier.</h2><p class='it'>L'autre attendra son tour.</p>"),
   cta("Tu votes 1 ou 2&nbsp;?", "Écris ton chiffre en commentaire." + ABO)])

# Mardi 22/12 — marine, Juste dose, résolutions (chiffre sourcé)
P(id="f05", slug="2026-12-22_resolutions-qui-tiennent", date="2026-12-22T18:00:00", theme="marine", pilier="Juste dose",
  title="Tes résolutions 2027 qui tiennent",
  text="« Arrêter de travailler le soir » ou « fermer l'ordi à 19 h » ? Dans une étude sur plus de 1 000 personnes suivies un an, les résolutions formulées en « faire » ont mieux tenu que celles en « arrêter » : 58,9 % contre 47,1 %. Ta résolution 2027 : A (faire) ou B (arrêter) ?\n\n#objectifs #resolutions " + H,
  slides=[cover("Tes résolutions 2027 qui tiennent", "Une seule règle&nbsp;: dis ce que tu vas faire, pas ce que tu arrêtes."),
   s(f"<div class='big'>58,9&nbsp;%</div><p>de réussite à un an pour les résolutions formulées en «&nbsp;faire&nbsp;». Contre 47,1&nbsp;% pour celles en «&nbsp;arrêter&nbsp;».</p><div class='src'>{OSC}</div>"),
   s("<div class='kicker'>Au lieu de</div><h2>«&nbsp;Arrêter de travailler le soir.&nbsp;»</h2><div class='rule'></div><div class='kicker'>Écris</div><h2>«&nbsp;Fermer l'ordi à 19&nbsp;h, 3 soirs par semaine.&nbsp;»</h2>"),
   s("<div class='kicker'>Au lieu de</div><h2>«&nbsp;Arrêter de tout faire seul.&nbsp;»</h2><div class='rule'></div><div class='kicker'>Écris</div><h2>«&nbsp;Confier une tâche par semaine.&nbsp;»</h2>"),
   s("<div class='kicker'>Au lieu de</div><h2>«&nbsp;Arrêter de procrastiner.&nbsp;»</h2><div class='rule'></div><div class='kicker'>Écris</div><h2>«&nbsp;Faire ma tâche clé avant 10&nbsp;h.&nbsp;»</h2>"),
   s("<h2>«&nbsp;Arrêter&nbsp;» te dit ce que tu fuis.</h2><p class='it'>«&nbsp;Faire&nbsp;» te dit où tu vas. Et quand.</p>"),
   cta("Ta résolution 2027&nbsp;: A (faire) ou B (arrêter)&nbsp;?", "Écris A ou B en commentaire." + ABO)])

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
