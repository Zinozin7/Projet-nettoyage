# -*- coding: utf-8 -*-
"""Génère les pages « Débarras <ville> » du site balayo-debarras.

Usage : python3 outils-debarras/generer-pages-villes.py
Les prix sont lus dans balayo-debarras/assets/js/main.js (objet PRIX) :
changez-les là, puis relancez ce script.
"""
import html, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "balayo-debarras")
DOMAINE = "https://debarras-encombrants-paris.fr/"
TEL, TEL_AFF = "0786438005", "07 86 43 80 05"

DEPTS = {
    "75": "Paris", "77": "Seine-et-Marne", "78": "Yvelines", "91": "Essonne",
    "92": "Hauts-de-Seine", "93": "Seine-Saint-Denis", "94": "Val-de-Marne", "95": "Val-d'Oise",
}

# Contexte du logement selon la zone (texte propre à chaque groupe)
CONTEXTE = {
    "paris": ("Immeubles anciens, étages sans ascenseur, cages d'escalier étroites, caves en sous-sol et stationnement compliqué : "
              "à Paris, un débarras se joue souvent dans l'escalier et sur le trottoir. On vient avec l'équipe adaptée, on prévoit "
              "le stationnement du camion au plus près et on protège les parties communes pendant la descente."),
    "petite": ("Entre immeubles collectifs, résidences avec caves et box, pavillons et locaux d'activité, la petite couronne mélange "
               "tous les cas de figure. On adapte l'équipe et le camion au chantier : quelques objets à descendre d'un appartement, "
               "une cave pleine ou un local professionnel à vider."),
    "grande": ("Maisons avec garage, grenier, sous-sol ou abri de jardin : en grande couronne, les volumes sont souvent plus importants. "
               "On vient avec un camion benne et une équipe dimensionnés pour vider une maison entière, dépendances comprises, "
               "en une seule intervention quand c'est possible."),
}

VILLES = [
    # slug, nom, dept, groupe, phrase d'accroche, communes voisines
    ("paris", "Paris", "75", "paris", "dans les 20 arrondissements de la capitale",
     ["Boulogne-Billancourt", "Montreuil", "Saint-Denis", "Vincennes", "Issy-les-Moulineaux", "Ivry-sur-Seine", "Neuilly-sur-Seine", "Levallois-Perret"]),
    ("boulogne-billancourt", "Boulogne-Billancourt", "92", "petite", "dans la commune la plus peuplée des Hauts-de-Seine",
     ["Issy-les-Moulineaux", "Sèvres", "Saint-Cloud", "Meudon", "Paris 16e"]),
    ("nanterre", "Nanterre", "92", "petite", "dans la préfecture des Hauts-de-Seine",
     ["Rueil-Malmaison", "Puteaux", "Courbevoie", "Colombes", "Suresnes"]),
    ("saint-denis", "Saint-Denis", "93", "petite", "dans la sous-préfecture de la Seine-Saint-Denis",
     ["Aubervilliers", "Saint-Ouen-sur-Seine", "Épinay-sur-Seine", "Stains", "La Courneuve"]),
    ("montreuil", "Montreuil", "93", "petite", "aux portes de l'est parisien",
     ["Bagnolet", "Vincennes", "Fontenay-sous-Bois", "Rosny-sous-Bois", "Romainville"]),
    ("creteil", "Créteil", "94", "petite", "dans la préfecture du Val-de-Marne",
     ["Maisons-Alfort", "Saint-Maur-des-Fossés", "Bonneuil-sur-Marne", "Choisy-le-Roi", "Alfortville"]),
    ("vitry-sur-seine", "Vitry-sur-Seine", "94", "petite", "en bord de Seine, dans le Val-de-Marne",
     ["Ivry-sur-Seine", "Villejuif", "Choisy-le-Roi", "Thiais", "Alfortville"]),
    ("argenteuil", "Argenteuil", "95", "grande", "dans la commune la plus peuplée du Val-d'Oise",
     ["Bezons", "Sartrouville", "Cormeilles-en-Parisis", "Sannois", "Gennevilliers"]),
    ("cergy", "Cergy", "95", "grande", "au cœur de l'agglomération de Cergy-Pontoise",
     ["Pontoise", "Osny", "Vauréal", "Jouy-le-Moutier", "Éragny"]),
    ("versailles", "Versailles", "78", "grande", "dans la préfecture des Yvelines",
     ["Le Chesnay-Rocquencourt", "Viroflay", "Buc", "Saint-Cyr-l'École", "Vélizy-Villacoublay"]),
    ("saint-germain-en-laye", "Saint-Germain-en-Laye", "78", "grande", "dans la sous-préfecture des Yvelines",
     ["Le Pecq", "Poissy", "Maisons-Laffitte", "Chambourcy", "Le Vésinet"]),
    ("evry-courcouronnes", "Évry-Courcouronnes", "91", "grande", "dans la préfecture de l'Essonne",
     ["Corbeil-Essonnes", "Ris-Orangis", "Lisses", "Bondoufle", "Grigny"]),
    ("massy", "Massy", "91", "grande", "dans le nord de l'Essonne",
     ["Palaiseau", "Antony", "Verrières-le-Buisson", "Wissous", "Champlan"]),
    ("meaux", "Meaux", "77", "grande", "dans la commune la plus peuplée de Seine-et-Marne",
     ["Trilport", "Nanteuil-lès-Meaux", "Villenoy", "Crégy-lès-Meaux", "Chauconin-Neufmontiers"]),
    ("melun", "Melun", "77", "grande", "dans la préfecture de Seine-et-Marne",
     ["Dammarie-lès-Lys", "Le Mée-sur-Seine", "Vaux-le-Pénil", "Rubelles", "Saint-Fargeau-Ponthierry"]),
]
PERSO = {
 "paris": ("Débarrasser à Paris, étage par étage",
  ["le Marais", "Montmartre", "Belleville", "les Batignolles", "le 15e", "le 20e"],
  "Chambre de bonne au 6e sans ascenseur, cave voûtée d'un immeuble haussmannien, appartement familial à vider avant une vente : à Paris, le plus long n'est pas de charger le camion mais de descendre les objets. On compte le nombre d'étages et la largeur de l'escalier dès le devis, pour venir avec le bon nombre de bras.",
  ("Pouvez-vous intervenir dans un immeuble sans ascenseur ?", "Oui, c'est très fréquent à Paris. Nous descendons les meubles et les encombrants à la main, en démontant ce qui ne passe pas dans l'escalier. L'étage et l'absence d'ascenseur sont pris en compte dans le devis, sans surprise le jour J.")),
 "boulogne-billancourt": ("Appartements, caves et box à Boulogne",
  ["le Trapèze", "le Point-du-Jour", "les Princes-Marmottan", "Billancourt", "le centre-ville"],
  "À Boulogne-Billancourt, beaucoup de demandes concernent des appartements familiaux à vider avant une vente ou une succession, et des caves ou box d'immeubles remplis au fil des années. On organise l'intervention avec le gardien ou le syndic si besoin, pour l'accès à la cave et au local poubelles.",
  ("Pouvez-vous vider seulement une cave ou un box ?", "Oui. Une cave ou un box se débarrasse en général en une seule intervention, souvent en quelques heures. Envoyez-nous une photo de l'intérieur : le prix dépend surtout du volume et de l'accès.")),
 "nanterre": ("Logements, bureaux et fins de bail à Nanterre",
  ["le centre ancien", "les abords de La Défense", "le quartier de l'université", "le Petit-Nanterre"],
  "Entre les logements familiaux, les studios loués près de l'université et les bureaux proches de La Défense, Nanterre mélange particuliers et professionnels. Fin de bail d'un étudiant, local à rendre vide, réserve à libérer : on s'adapte au calendrier de l'état des lieux.",
  ("Pouvez-vous intervenir avant un état des lieux de sortie ?", "Oui. Dites-nous la date de l'état des lieux : on planifie le débarras et le nettoyage de fin de débarras avant. Si le logement doit être rendu impeccable, ajoutez le nettoyage approfondi en option.")),
 "saint-denis": ("Particuliers et locaux pros à Saint-Denis",
  ["le centre-ville", "la Plaine Saint-Denis", "les abords du Stade de France", "Pleyel"],
  "À Saint-Denis, on intervient aussi bien chez les particuliers que pour les entreprises de la Plaine : bureaux à vider après un déménagement, réserves et locaux d'activité à libérer, mobilier et matériel à évacuer. Pour les pros, on peut intervenir tôt le matin ou en fin de journée pour ne pas gêner l'activité.",
  ("Intervenez-vous pour les entreprises et les bureaux ?", "Oui. Bureaux, open spaces, réserves ou commerces : nous évacuons le mobilier, le matériel et les archives, puis nous laissons les locaux propres. Le devis est établi au nom de votre société.")),
 "montreuil": ("Maisons de ville et ateliers à Montreuil",
  ["le Bas-Montreuil", "la Croix-de-Chavaux", "les Murs à pêches", "le Haut-Montreuil"],
  "Maisons de ville avec cave et jardin, anciens ateliers transformés en logements, appartements en immeuble : à Montreuil, les débarras sont rarement standards. Matériaux restants de travaux, outils, vieux meubles d'atelier : on trie sur place ce qui part en recyclage et ce qui part en déchèterie.",
  ("Reprenez-vous les restes de travaux et les matériaux ?", "Oui, dans la limite des déchets acceptés en déchèterie professionnelle : bois, plâtre, carrelage, menuiseries, cartons. Les déchets dangereux (amiante, produits chimiques) relèvent de filières spécialisées : signalez-les au devis.")),
 "creteil": ("Résidences, caves et pavillons à Créteil",
  ["Créteil-Village", "le Mont-Mesly", "les abords du lac", "l'Échat", "la Croix-des-Mèches"],
  "Créteil compte beaucoup de résidences avec caves et box, mais aussi des pavillons. Cave remplie depuis des années, appartement à vider après un déménagement, garage à libérer : on vient avec un camion benne adapté et on repart avec tout, sans vous laisser de sacs à descendre.",
  ("Faut-il être présent pendant le débarras ?", "Pas forcément. Si vous ne pouvez pas être là, vous pouvez nous confier les clés ou l'accès. Nous vous envoyons des photos avant et après l'intervention.")),
 "vitry-sur-seine": ("Pavillons, appartements et ateliers à Vitry",
  ["le centre-ville", "le Port-à-l'Anglais", "les Ardoines", "Coteau-Malassis"],
  "À Vitry-sur-Seine, les pavillons avec sous-sol et garage côtoient les immeubles et les anciens locaux d'activité. Sous-sol encombré, garage plein, appartement à vider : on chiffre le volume réel sur photos pour éviter les mauvaises surprises.",
  ("Pouvez-vous débarrasser un sous-sol ou un garage de pavillon ?", "Oui. Sous-sols, garages et abris de jardin font partie de nos interventions les plus courantes en pavillon. Pensez à nous dire si l'accès se fait par un escalier étroit : on prévoit l'équipe en conséquence.")),
 "argenteuil": ("Pavillons et appartements à Argenteuil",
  ["le centre-ville", "les Coteaux", "Orgemont", "le Val-Notre-Dame", "Val-d'Argent"],
  "Argenteuil mêle grands ensembles, quartiers pavillonnaires et maisons sur les coteaux. Pour une maison à vider après une succession, on peut tout prendre en une fois : pièces de vie, sous-sol, garage et abri de jardin, puis laisser les lieux propres pour la vente.",
  ("Pouvez-vous vider une maison entière après une succession ?", "Oui. Nous vidons la maison pièce par pièce, dépendances comprises, avec discrétion. Si vous souhaitez garder certains objets, mettez-les de côté avant notre passage : nous évacuons tout le reste.")),
 "cergy": ("Maisons, appartements et fins de bail à Cergy",
  ["Cergy-le-Haut", "Cergy-Préfecture", "Cergy-Saint-Christophe", "le Village", "les Hauts-de-Cergy"],
  "Ville étudiante et ville de familles, Cergy concentre des fins de bail de studios, des appartements à rendre vides et des maisons à débarrasser. Pour un studio meublé à vider rapidement, une intervention courte suffit souvent.",
  ("Pouvez-vous vider un studio meublé rapidement ?", "Oui. Un studio meublé se vide en général en une seule intervention. Envoyez quelques photos par WhatsApp : vous recevez un prix, et nous intervenons en 48 heures maximum après validation.")),
 "versailles": ("Grands appartements et maisons à Versailles",
  ["Notre-Dame", "Saint-Louis", "Montreuil", "Porchefontaine", "les Chantiers", "Clagny-Glatigny"],
  "À Versailles, on rencontre souvent de grands appartements anciens, des maisons avec grenier et cave, et des successions avec beaucoup de mobilier. On prend le temps de protéger les parties communes et les escaliers anciens pendant la descente des meubles.",
  ("Prenez-vous soin des parties communes et des escaliers ?", "Oui. Nous protégeons les angles, les rampes et les sols fragiles quand c'est nécessaire, et nous nettoyons le passage après l'intervention.")),
 "saint-germain-en-laye": ("Maisons, greniers et successions à Saint-Germain",
  ["le centre historique", "Fourqueux", "le Bel-Air", "les abords de la forêt"],
  "Maisons familiales avec grenier et sous-sol, appartements du centre historique, successions : à Saint-Germain-en-Laye, les volumes sont souvent importants et les accès parfois étroits. On repère l'accès et le stationnement du camion dès le devis.",
  ("Pouvez-vous vider un grenier difficile d'accès ?", "Oui. Greniers sous les toits, escaliers escamotables ou trappes étroites : nous descendons tout à la main et démontons ce qui ne passe pas. L'accès est pris en compte dans le devis.")),
 "evry-courcouronnes": ("Logements et locaux à Évry-Courcouronnes",
  ["Évry-Centre", "les Pyramides", "Courcouronnes", "le Bois-Sauvage", "les Épinettes"],
  "À Évry-Courcouronnes, on intervient dans les appartements des grandes résidences, les maisons de Courcouronnes et les locaux d'entreprises. Encombrants d'un déménagement, appartement à rendre au bailleur, local professionnel à libérer : un seul devis couvre l'enlèvement et le nettoyage.",
  ("Pouvez-vous libérer un logement avant de le rendre au bailleur ?", "Oui. Nous enlevons tout ce qui reste et faisons le nettoyage de fin de débarras. Pour un état des lieux exigeant, ajoutez le nettoyage approfondi en option dans le même devis.")),
 "massy": ("Appartements, pavillons et bureaux à Massy",
  ["Massy-Atlantis", "Villaine", "le centre-ville", "Vilgénis", "le Grand Ensemble"],
  "Massy combine pavillons, grandes résidences et bureaux autour d'Atlantis et des gares. Particuliers qui déménagent, entreprises qui réaménagent leurs locaux : on évacue le mobilier et le matériel, et on laisse un espace propre.",
  ("Récupérez-vous le mobilier de bureau usagé ?", "Oui : bureaux, sièges, armoires, cloisons amovibles et petit matériel. Le mobilier en bon état part en réemploi quand c'est possible, le reste en recyclage ou en déchèterie.")),
 "meaux": ("Maisons et dépendances à Meaux",
  ["le centre historique", "Beauval", "la Pierre-Collinet"],
  "Autour de Meaux, beaucoup de maisons ont un garage, un grenier, une cave ou un abri de jardin bien remplis. Pour vider une maison entière, on vient avec un camion benne et une équipe dimensionnés pour faire le maximum en une seule journée.",
  ("Combien de temps faut-il pour vider une maison ?", "Cela dépend du volume, mais une maison se vide le plus souvent en une à deux journées, dépendances comprises. Le devis vous indique la durée prévue.")),
 "melun": ("Maisons, appartements et successions à Melun",
  ["le centre-ville", "l'île Saint-Étienne", "Montaigu", "l'Almont", "les Mézereaux"],
  "À Melun et dans l'agglomération, on intervient pour des appartements du centre, des maisons avec dépendances et des successions. On peut organiser l'intervention en votre absence et vous envoyer des photos avant et après.",
  ("Pouvez-vous intervenir si j'habite loin de Melun ?", "Oui. Pour une succession ou un bien à vider à distance, il suffit de nous donner accès au logement. Nous vous tenons informé par photos, du début à la fin.")),
}

NOM_VERS_SLUG = {v[1]: v[0] for v in VILLES}

LIBELLES = {"objet": "Quelques objets", "cave": "Cave / garage", "studio": "Studio – T2",
            "t3": "T3 – T4", "maison": "Maison", "pro": "Local pro"}


def e(t):
    return html.escape(t, quote=True)


def lire_prix():
    js = open(os.path.join(ROOT, "assets/js/main.js"), encoding="utf-8").read()
    prix = {}
    for k, p in re.findall(r'"(\w+)":\s*\{\s*prix:\s*(null|"[^"]*")', js):
        prix[k] = "Sur devis" if p == "null" else p.strip('"')
    return prix


def page_nom(slug):
    return "debarras-%s.html" % slug


def liens_villes_footer():
    return " · ".join('<a href="%s">%s</a>' % (page_nom(s), e(n)) for s, n, *_ in VILLES)


def gabarit():
    """Reprend l'en-tête, le menu et le pied de page des mentions légales."""
    src = open(os.path.join(ROOT, "mentions-legales.html"), encoding="utf-8").read()
    head_links = src[src.index('<link rel="preconnect"'):src.index("<style>")]
    corps_debut = src[src.index("<body>"):src.index("<main")]
    pied = src[src.index("<!-- ===================== PIED DE PAGE"):]
    flottant = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    flottant = flottant[flottant.index('<div class="floating">'):flottant.index('<script src="assets/js/main.js">')]
    pied = pied.replace('<script src="assets/js/main.js">', flottant + '<script src="assets/js/main.js">')
    return head_links, corps_debut, pied


def construire(v, prix, head_links, corps_debut, pied):
    slug, nom, dept, groupe, accroche, voisines = v
    dnom = DEPTS[dept]
    h2_local, quartiers, texte_local, faq_local = PERSO[slug]
    url = DOMAINE + page_nom(slug)
    i = [x[0] for x in VILLES].index(slug)
    leads = [
        "Particuliers et professionnels {a} : on vient chercher vos encombrants, on porte, on évacue vers les bonnes filières et on laisse les lieux propres. Intervention en 48 h maximum.",
        "Un canapé à sortir, une cave pleine ou un logement entier à vider {a} ? Balayo s'occupe du portage, de l'évacuation et du nettoyage de fin de débarras, en 48 h maximum.",
        "Débarras complet ou enlèvement de quelques objets {a}, pour les particuliers comme pour les pros : devis gratuit sur photos, intervention sous 48 h, lieux rendus propres.",
    ]
    lead = leads[i % 3].format(a=accroche)
    items = {
        "unite": "<b>Encombrants à l'unité</b> : canapé, matelas, frigo, lave-linge, armoire…",
        "logement": "<b>Appartement ou maison</b> : avant une vente, une location ou un déménagement",
        "cave": "<b>Cave, garage, grenier</b> : vidés de fond en comble",
        "succession": "<b>Succession</b> : le logement d'un proche, avec respect et à votre rythme",
        "diogene": "<b>Logement très encombré</b> : débarras puis nettoyage approfondi",
        "pro": "<b>Bureaux, commerces, réserves</b> : mobilier, archives, matériel",
    }
    ordre = {"paris": ["unite", "logement", "cave", "succession", "diogene", "pro"],
             "petite": ["logement", "cave", "unite", "pro", "succession", "diogene"],
             "grande": ["logement", "succession", "cave", "unite", "diogene", "pro"]}[groupe]
    if slug in ("saint-denis", "nanterre", "massy"):
        ordre = ["pro"] + [o for o in ordre if o != "pro"]
    liste = "".join("\n          <li>%s</li>" % items[o] for o in ordre) + "\n        "
    titre = "Débarras %s (%s) : enlèvement d'encombrants en 48 h | Balayo Débarras" % (nom, dept)
    desc = ("Débarras et enlèvement d'encombrants à %s (%s) pour particuliers et professionnels. "
            "Tous quartiers (%s…). Intervention en 48 h max, dès 35 €/m³, nettoyage de fin de débarras inclus." % (nom, dept, ", ".join(quartiers[:2])))
    if slug == "paris":
        mairie = ("La Ville de Paris propose un enlèvement des encombrants sur rendez-vous, à déposer devant l'immeuble. "
                  "C'est une bonne solution pour un ou deux objets que vous pouvez descendre vous-même. Balayo intervient quand il faut "
                  "porter depuis les étages, vider une cave ou un logement entier, ou aller plus vite.")
    else:
        mairie = ("Beaucoup de communes et d'intercommunalités proposent un ramassage des encombrants, sur rendez-vous ou à jours fixes, "
                  "avec des limites de volume et de type d'objets : renseignez-vous auprès de la mairie de %s. Balayo intervient quand "
                  "il faut porter depuis l'étage, vider un logement, une cave ou un local entier, ou aller plus vite." % nom)
    faq = [
        ("Sous quel délai intervenez-vous à %s ?" % nom,
         "Nous intervenons à %s en 48 heures maximum après la validation du devis. Le devis est gratuit et vous le recevez avant toute intervention." % nom),
        ("Combien coûte un débarras à %s ?" % nom,
         "Comptez dès 35 € par m³, nettoyage de fin de débarras inclus. Le prix exact dépend du volume, de l'étage, de l'accès et du type d'objets. Envoyez-nous quelques photos pour un devis précis."),
        faq_local,
        ("La mairie de %s ne ramasse-t-elle pas déjà les encombrants ?" % nom, mairie),
        ("Intervenez-vous aussi autour de %s ?" % nom,
         "Oui. Nous intervenons dans tout le département %s (%s) et dans toute l'Île-de-France, notamment à %s." % (dnom if dept != "75" else "de Paris", dept, ", ".join(voisines[:4]))),
    ]
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": "Débarras et enlèvement d'encombrants à %s" % nom,
         "serviceType": "Débarras", "url": url,
         "provider": {"@type": "LocalBusiness", "name": "Balayo Débarras", "telephone": "+33786438005", "url": DOMAINE},
         "areaServed": {"@type": "City", "name": nom}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOMAINE},
            {"@type": "ListItem", "position": 2, "name": "Débarras %s" % nom, "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]},
    ]
    ld_html = "\n".join('<script type="application/ld+json">\n%s\n</script>' % json.dumps(x, ensure_ascii=False, indent=1) for x in ld)

    chips_v = "".join(
        ('<a href="%s">%s</a>' % (page_nom(NOM_VERS_SLUG[c]), e(c))) if c in NOM_VERS_SLUG else "<span>%s</span>" % e(c)
        for c in voisines)
    lignes_prix = "".join('<li><span>%s</span><b>%s</b></li>' % (LIBELLES[k], e(prix.get(k, "Sur devis"))) for k in LIBELLES)
    if slug == "paris":
        arr = "".join("<span>Paris %s</span>" % ("1er" if i == 1 else "%de" % i) for i in range(1, 21))
        bloc_arr = '<h3 class="mini">Tous les arrondissements</h3><div class="cities">%s</div>' % arr
    else:
        bloc_arr = ""
    autres = " · ".join('<a href="%s">%s</a>' % (page_nom(s), e(n)) for s, n, *_ in VILLES if s != slug)

    corps = """<main class="ville">
  <section class="ville-hero">
    <div class="container ville-hero-grid">
      <div>
        <nav class="fil" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a> › <a href="index.html#zones">Zones</a> › <span>{nom}</span></nav>
        <h1>Débarras et enlèvement d'encombrants à {nom} <span class="dpt">({dept})</span></h1>
        <p class="lead">{lead}</p>
        <div class="cta-row">
          <a href="index.html#devis" class="btn btn-dark">Demander mon devis gratuit</a>
          <a href="tel:{tel}" class="btn btn-line">Appeler le {tel_aff}</a>
        </div>
        <p class="tel-txt">Ou par WhatsApp au {tel_aff}, avec quelques photos.</p>
      </div>
      <aside class="ville-card">
        <span class="tag">Zone d'intervention</span>
        <strong>{nom}</strong>
        <span class="dnum">{dept} · {dnom}</span>
        <ul>
          <li>Intervention en 48 h max</li>
          <li>Dès 35 €/m³, nettoyage de fin de débarras inclus</li>
          <li>Devis gratuit, sur photos ou sur place</li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="ville-sec">
    <div class="container ville-cols">
      <div>
        <h2>Ce qu'on débarrasse à {nom}</h2>
        <ul class="ville-list">{liste}</ul>
      </div>
      <div>
        <h2>{h2_local}</h2>
        <p>{texte_local}</p>
        <p>{contexte}</p>
        <p><b>Quartiers desservis :</b> {quartiers}, et tout le reste de la ville.</p>
        <p>Les encombrants partent vers les filières adaptées : déchèterie, recyclage, réemploi quand c'est possible.</p>
      </div>
    </div>
  </section>

  <section class="ville-prix">
    <div class="container ville-cols">
      <div>
        <h2>Prix indicatifs à {nom}</h2>
        <p>Les mêmes tarifs partout en Île-de-France. Le prix exact dépend du volume, de l'étage, de l'accès et du type d'objets.</p>
        <ul class="prix-list">{lignes_prix}</ul>
        <a href="index.html#devis" class="btn btn-mou">Obtenir mon prix exact</a>
      </div>
      <div class="clean-levels ville-clean">
        <div class="lvl inc">
          <span class="tag">Toujours inclus</span>
          <h3>Nettoyage de fin de débarras</h3>
          <ul><li>Sols balayés et aspirés</li><li>Sols lavés</li><li>Poussière enlevée sur les surfaces</li><li>Lieux rendus vides et propres</li></ul>
        </div>
        <div class="lvl opt">
          <span class="tag">En option, sur devis</span>
          <h3>Nettoyage approfondi</h3>
          <ul><li>Cuisine et sanitaires</li><li>Vitres, portes, placards</li><li>Désinfection, cas Diogène</li></ul>
        </div>
      </div>
    </div>
  </section>

  <section class="ville-sec">
    <div class="container">
      <h2>Autour de {nom}</h2>
      <p class="muted">Nous intervenons aussi dans les communes voisines :</p>
      <div class="cities">{chips_v}</div>
      {bloc_arr}
    </div>
  </section>

  <section class="ville-sec alt">
    <div class="container">
      <h2 class="center">Questions fréquentes à {nom}</h2>
      <div class="faq">
{faq_html}
      </div>
    </div>
  </section>

  <section class="ville-cta">
    <div class="container">
      <h2>Un débarras à {nom} ? Devis gratuit, intervention en 48 h.</h2>
      <div class="cta-row">
        <a href="index.html#devis" class="btn btn-dark">Demander mon devis gratuit</a>
        <a href="tel:{tel}" class="btn btn-line-light">Appeler le {tel_aff}</a>
      </div>
      <p class="autres">Débarras ailleurs en Île-de-France : {autres}</p>
    </div>
  </section>
</main>
""".format(nom=e(nom), dept=dept, dnom=e(dnom), accroche=e(accroche), tel=TEL, tel_aff=TEL_AFF,
           contexte=e(CONTEXTE[groupe]), h2_local=e(h2_local), lead=e(lead), liste=liste, texte_local=e(texte_local), quartiers=e(", ".join(quartiers)), lignes_prix=lignes_prix, chips_v=chips_v, bloc_arr=bloc_arr, autres=autres,
           faq_html="\n".join('        <details><summary>%s</summary><p>%s</p></details>' % (e(q), e(r)) for q, r in faq))

    tete = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="fr_FR">
<meta name="theme-color" content="#1F3D33">

{head_links}{ld}
</head>
""".format(titre=e(titre), desc=e(desc), url=url, head_links=head_links, ld=ld_html)
    return tete + corps_debut + corps + pied


def ajouter_footer_villes(src):
    bloc = '<p class="footer-villes">Débarras à : %s</p>\n    ' % liens_villes_footer()
    src = re.sub(r'<p class="footer-villes">.*?</p>\n    ', "", src, flags=re.S)
    return src.replace('<div class="footer-bottom">', bloc + '<div class="footer-bottom">', 1)


def main():
    # 1) pied de page commun : liens vers les villes
    for f in ["index.html", "mentions-legales.html", "politique-de-confidentialite.html"]:
        p = os.path.join(ROOT, f)
        s = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(ajouter_footer_villes(s))

    # 2) pages villes
    prix = lire_prix()
    head_links, corps_debut, pied = gabarit()
    for v in VILLES:
        open(os.path.join(ROOT, page_nom(v[0])), "w", encoding="utf-8").write(
            construire(v, prix, head_links, corps_debut, pied))

    # 3) page d'accueil : pastilles de villes cliquables
    p = os.path.join(ROOT, "index.html")
    s = open(p, encoding="utf-8").read()
    def pastille(m):
        n = html.unescape(m.group(2))
        if n in NOM_VERS_SLUG:
            return '<a href="%s">%s</a>' % (page_nom(NOM_VERS_SLUG[n]), m.group(2))
        if n == "Évry" and "Évry-Courcouronnes" in NOM_VERS_SLUG:
            return '<a href="%s">%s</a>' % (page_nom(NOM_VERS_SLUG["Évry-Courcouronnes"]), m.group(2))
        return m.group(0)
    deb = s.index('<div class="cities">'); fin = s.index("</div>", deb)
    zone = re.sub(r'<(span|a)(?: href="[^"]*")?>([^<]+)</\1>', pastille, s[deb:fin])
    s = s[:deb] + zone + s[fin:]
    open(p, "w", encoding="utf-8").write(s)

    # 4) plan du site
    urls = [DOMAINE] + [DOMAINE + page_nom(v[0]) for v in VILLES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    print("%d pages villes générées" % len(VILLES))


if __name__ == "__main__":
    main()
