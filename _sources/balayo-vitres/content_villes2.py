"""Deuxième vague de pages ville (décembre 2026) : communes proches du siège
et bords de Marne. Mêmes règles de vocabulaire que content_villes.py."""

INTRO_EX = "Voici comment nous organisons le nettoyage de vitres selon le type de bâtiment. Chaque devis est établi après échange sur votre situation."


def _v(slug, nom, cp, dept_slug, dept_nom, dept_dans, **k):
    d = {
        "slug": slug, "nom": nom, "cp": cp,
        "dept_slug": dept_slug, "dept_nom": dept_nom, "dept_dans": dept_dans,
        "title": f"Nettoyage de vitres à {nom} ({cp}) | Balayo Vitres",
        "eyebrow": f"{nom} · {cp}",
        "h1": f"Nettoyage de vitres à {nom}",
        "alt": f"Nettoyage de vitres à la raclette, intervention Balayo Vitres à {nom}",
        "contexte_eyebrow": f"Les vitres à {nom}",
        "situations_titre": f"Les demandes que nous recevons le plus souvent à {nom}",
        "exemples_titre": f"Trois interventions types à {nom}",
        "exemples_intro": INTRO_EX,
        "secteurs_titre": f"Votre laveur de vitres à {nom}",
        "voisines_texte": "Nous intervenons aussi dans les communes voisines :",
        "faq_titre": f"Questions fréquentes à {nom}",
        "cta_titre": f"Un devis pour vos vitres à {nom} ?",
    }
    d.update(k)
    return d


SM = ("seine-et-marne", "Seine-et-Marne", "en Seine-et-Marne")
VDM = ("val-de-marne", "Val-de-Marne", "dans le Val-de-Marne")
SSD = ("seine-saint-denis", "Seine-Saint-Denis", "en Seine-Saint-Denis")

CHELLES = _v(
    "chelles", "Chelles", "77500", *SM,
    description="Nettoyage de vitres à Chelles : pavillons, appartements du centre, vérandas et vitrines, à quelques minutes de notre siège. Devis gratuit.",
    lead="À quelques minutes de notre siège de Lagny, nous nettoyons les vitres des pavillons, appartements et commerces de Chelles, des bords de Marne aux Coudreaux. Demandez votre devis gratuit.",
    reassurance=[("pin", "À 10 minutes de notre siège"), ("check", "Devis gratuit")],
    contexte_titre="Une grande ville pavillonnaire au bord de la Marne",
    contexte=[
        "Chelles est l'une des plus grandes villes de Seine-et-Marne, et une grande partie de ses habitants vivent en pavillon. Les maisons y ont souvent une baie coulissante sur jardin, des fenêtres sur deux niveaux et parfois une véranda ajoutée au fil des ans. Autour de la gare et dans le centre, les résidences en étage ont des balcons et des portes-fenêtres à entretenir des deux côtés.",
        "Au sud, les quartiers proches de la Marne connaissent l'humidité et les brumes du matin, qui laissent un voile terne sur les vitres. Au nord, vers les Coudreaux et les hauteurs, les jardins arborés apportent pollen et feuilles selon la saison.",
    ],
    situations=[
        "Baies coulissantes et rails de pavillons sur jardin",
        "Vitres de balcon dans les résidences proches de la gare",
        "Vérandas ternies par le pollen et la pluie",
        "Vitrines de commerces du centre-ville",
        "Vitres à remettre en état avant une vente",
    ],
    exemples=[
        ("home", "Pavillon avec jardin",
         "Fenêtres du rez-de-chaussée et de l'étage, baie coulissante, rails et cadres, intérieur et extérieur, en une seule visite."),
        ("building", "Appartement en résidence",
         "Fenêtres et portes-fenêtres nettoyées des deux côtés, vitres de balcon comprises, depuis l'intérieur du logement."),
        ("veranda", "Maison avec véranda",
         "Parois vitrées de la véranda, côté jardin et côté intérieur. Pour la toiture vitrée, l'accès est vérifié au moment du devis."),
    ],
    secteurs_texte="Nous intervenons dans tous les quartiers de Chelles :",
    secteurs=["Centre-ville et gare", "Les Coudreaux et les hauteurs", "Quartiers des bords de Marne"],
    voisines=["Vaires-sur-Marne", "Brou-sur-Chantereine", "Courtry", "Gournay-sur-Marne", "Montfermeil", "Gagny"],
    faq=[
        ("Combien de temps faut-il pour les vitres d'un pavillon ?",
         "Pour un pavillon classique de Chelles avec une baie sur jardin, comptez en général une demi-journée. Le temps exact dépend du nombre de fenêtres et de leur accès : nous vous le précisons dans le devis."),
        ("Nettoyez-vous aussi les rails des baies coulissantes ?",
         "Oui. Les rails sont aspirés et essuyés, et les cadres sont nettoyés en même temps que les vitres. Cela évite que la saleté retombe sur le vitrage dès la première ouverture."),
        ("Chelles est-elle loin de votre siège ?",
         "Non, notre siège est à Lagny-sur-Marne, à une dizaine de minutes. Nous intervenons donc souvent à Chelles et pouvons proposer des créneaux rapides."),
    ],
    cta_texte="Indiquez votre quartier, le type de logement et le nombre de fenêtres : nous vous répondons rapidement avec un devis gratuit et sans engagement.",
)

BUSSY = _v(
    "bussy-saint-georges", "Bussy-Saint-Georges", "77600", *SM,
    description="Nettoyage de vitres à Bussy-Saint-Georges : résidences récentes, maisons à grandes baies, commerces et bureaux. Devis gratuit.",
    lead="Résidences récentes, maisons de ville et grandes baies vitrées : nous nettoyons les vitres des particuliers et des commerces de Bussy-Saint-Georges, au moment qui vous arrange. Demandez votre devis gratuit.",
    reassurance=[("bay", "Spécialistes des grandes baies"), ("check", "Devis gratuit")],
    contexte_titre="Une ville récente, très vitrée",
    contexte=[
        "Bussy-Saint-Georges s'est construite en grande partie depuis les années 1990, dans le secteur de Marne-la-Vallée. Résultat : beaucoup de logements récents aux grandes surfaces vitrées, baies du sol au plafond, garde-corps en verre et fenêtres oscillo-battantes. Ces vitrages laissent passer beaucoup de lumière, mais chaque trace s'y voit aussitôt.",
        "Autour de la gare du RER A et du centre-ville, les résidences en étage côtoient commerces et services. Plus loin, les quartiers de maisons de ville et les parcs d'activités complètent une ville où particuliers et entreprises ont des besoins très différents.",
    ],
    situations=[
        "Baies vitrées du sol au plafond dans les résidences récentes",
        "Garde-corps et balcons vitrés",
        "Fenêtres oscillo-battantes en étage",
        "Vitrines et portes vitrées de commerces",
        "Vitres de bureaux dans les parcs d'activités",
    ],
    exemples=[
        ("bay", "Appartement à grandes baies",
         "Baies du sol au plafond, porte-fenêtre et garde-corps vitré du balcon, nettoyés côté intérieur et côté extérieur accessible."),
        ("home", "Maison de ville récente",
         "Fenêtres oscillo-battantes, baie sur jardin et vitres d'étage, avec cadres et appuis, en une seule visite."),
        ("shop", "Commerce du centre",
         "Vitrine et porte d'entrée nettoyées de façon ponctuelle ou récurrente, au moment qui vous arrange, avec facture."),
    ],
    secteurs_texte="Nous intervenons dans toute la ville :",
    secteurs=["Centre-ville et gare", "Quartiers résidentiels récents", "Parcs d'activités"],
    voisines=["Bussy-Saint-Martin", "Collégien", "Ferrières-en-Brie", "Jossigny", "Montévrain", "Guermantes"],
    faq=[
        ("Pouvez-vous nettoyer des baies du sol au plafond ?",
         "Oui. Les grandes baies sont nettoyées avec des perches et des raclettes larges, ce qui permet d'atteindre le haut du vitrage sans échelle dans la plupart des logements."),
        ("Nettoyez-vous les garde-corps en verre des balcons ?",
         "Oui, les deux faces quand elles sont accessibles depuis le balcon. Les dépôts de pluie et de calcaire y sont fréquents : nous les retirons sans rayer le verre."),
        ("Intervenez-vous aussi pour les bureaux ?",
         "Oui. Pour les entreprises, le passage peut être ponctuel ou récurrent, au moment qui vous arrange. Le devis est établi sur mesure, sans avance immédiate, réservée aux particuliers."),
    ],
    cta_texte="Précisez le type de vitrages (baies, garde-corps, fenêtres) et l'étage : vous recevez rapidement un devis gratuit et sans engagement.",
)

SERRIS = _v(
    "serris", "Serris", "77700", *SM,
    description="Nettoyage de vitres à Serris et au Val d'Europe : appartements, maisons, commerces et locaux professionnels. Devis gratuit.",
    lead="Au cœur du Val d'Europe, nous nettoyons les vitres des appartements, des maisons et des commerces de Serris, de façon ponctuelle ou récurrente. Demandez votre devis gratuit.",
    reassurance=[("building", "Val d'Europe"), ("check", "Devis gratuit")],
    contexte_titre="Des immeubles d'inspiration classique au Val d'Europe",
    contexte=[
        "Le centre de Serris, au Val d'Europe, a été construit avec des immeubles d'inspiration classique : façades claires, hautes fenêtres à la française, balcons en fer forgé. Ces fenêtres à deux battants, souvent nombreuses par appartement, demandent un nettoyage côté intérieur et côté extérieur en ouvrant chaque battant.",
        "Autour, les quartiers de maisons récentes ont des baies sur jardin et des terrasses, tandis que la zone commerciale et les rues du centre réunissent boutiques, restaurants et cabinets aux vitrines très exposées au passage.",
    ],
    situations=[
        "Hautes fenêtres à la française dans les immeubles du centre",
        "Baies sur jardin dans les quartiers de maisons",
        "Vitrines de boutiques et de restaurants",
        "Vitres à nettoyer avant un état des lieux",
        "Locaux professionnels et cabinets",
    ],
    exemples=[
        ("building", "Appartement du centre",
         "Fenêtres à deux battants et portes-fenêtres sur balcon, nettoyées des deux côtés en ouvrant chaque battant, avec les cadres."),
        ("home", "Maison avec terrasse",
         "Baie vitrée sur terrasse, fenêtres d'étage et porte d'entrée vitrée, avec les rails et les appuis."),
        ("shop", "Boutique ou restaurant",
         "Vitrine, porte et vitres intérieures, avec un passage ponctuel ou récurrent au moment qui vous arrange."),
    ],
    secteurs_texte="Du centre du Val d'Europe aux quartiers résidentiels :",
    secteurs=["Centre urbain du Val d'Europe", "Quartiers de maisons", "Zone commerciale"],
    voisines=["Chessy", "Magny-le-Hongre", "Bailly-Romainvilliers", "Coupvray", "Montévrain", "Jossigny"],
    faq=[
        ("Combien de fenêtres compte en moyenne un appartement du centre ?",
         "Les appartements du centre de Serris ont souvent des fenêtres nombreuses et hautes. Indiquez leur nombre et l'étage dans votre demande : le devis en tient compte pour le temps d'intervention."),
        ("Pouvez-vous passer avant une remise de clés ?",
         "Oui. Pour un état des lieux, prévenez-nous de la date : nous planifions le nettoyage des vitres quelques jours avant pour que le logement soit rendu net."),
        ("Les commerces du Val d'Europe peuvent-ils avoir un passage régulier ?",
         "Oui, chaque semaine, tous les quinze jours ou chaque mois selon votre exposition au passage. Les horaires sont choisis pour ne pas gêner votre activité."),
    ],
    cta_texte="Décrivez votre logement ou votre local et le nombre de vitres : nous vous répondons avec un devis gratuit et sans engagement.",
)

MONTEVRAIN = _v(
    "montevrain", "Montévrain", "77144", *SM,
    description="Nettoyage de vitres à Montévrain : maisons et logements récents, baies vitrées, vérandas, tout près de notre siège de Lagny. Devis gratuit.",
    lead="Voisine directe de Lagny, Montévrain fait partie des communes où nous intervenons le plus vite. Maisons, appartements et vérandas : demandez votre devis gratuit.",
    reassurance=[("clock", "Commune voisine de notre siège"), ("check", "Devis gratuit")],
    contexte_titre="Une commune en pleine croissance, entre Lagny et le Val d'Europe",
    contexte=[
        "Montévrain a beaucoup grandi en quelques années : l'ancien village est entouré de quartiers neufs, avec des maisons et des petits immeubles aux grandes ouvertures vitrées. Les baies sur jardin, les portes-fenêtres et les balcons vitrés y sont la norme.",
        "Dans les logements neufs, le premier nettoyage après l'emménagement est souvent le plus long : traces de chantier, poussière de travaux et restes d'étiquettes sur les vitres. Côté ancien village et bords de Marne, ce sont plutôt les fenêtres traditionnelles et l'humidité de la rivière qui demandent de l'attention.",
    ],
    situations=[
        "Premier nettoyage de vitres après l'emménagement dans le neuf",
        "Baies vitrées sur jardin et terrasses",
        "Vitres de balcon dans les petits immeubles récents",
        "Fenêtres traditionnelles de l'ancien village",
        "Vérandas et pergolas vitrées",
    ],
    exemples=[
        ("sparkle", "Logement neuf après livraison",
         "Retrait des traces de plâtre, de peinture et des restes d'étiquettes, puis lavage des vitres, des cadres et des rails."),
        ("home", "Maison avec jardin",
         "Baies coulissantes, fenêtres d'étage et porte vitrée, nettoyées à l'intérieur et à l'extérieur en une seule visite."),
        ("veranda", "Véranda",
         "Parois vitrées, montants et seuils, côté jardin et côté intérieur, avec vérification de l'accès à la toiture lors du devis."),
    ],
    secteurs_texte="Dans toute la commune :",
    secteurs=["Ancien village", "Quartiers neufs", "Abords de la Marne"],
    voisines=["Lagny-sur-Marne", "Chanteloup-en-Brie", "Chessy", "Serris", "Bussy-Saint-Georges", "Saint-Thibault-des-Vignes"],
    faq=[
        ("Pouvez-vous retirer les traces de chantier sur des vitres neuves ?",
         "Oui. Plâtre, peinture, mastic et colle d'étiquettes sont retirés avec des outils adaptés au verre, sans le rayer, avant le lavage complet des vitres."),
        ("Intervenez-vous rapidement à Montévrain ?",
         "Oui, la commune touche Lagny-sur-Marne, où se trouve notre siège. Les délais y sont parmi les plus courts de notre zone d'intervention."),
        ("Faut-il être présent pendant l'intervention ?",
         "Pour les vitres intérieures, oui, ou une personne de confiance. Si seules les vitres extérieures accessibles sont concernées, il suffit de nous laisser l'accès au jardin."),
    ],
    cta_texte="Logement neuf, maison ou véranda : décrivez vos vitres et recevez rapidement un devis gratuit et sans engagement.",
)

CHAMPS = _v(
    "champs-sur-marne", "Champs-sur-Marne", "77420", *SM,
    description="Nettoyage de vitres à Champs-sur-Marne : maisons, résidences, locaux de la Cité Descartes et commerces. Devis gratuit.",
    lead="Maisons, appartements, commerces et locaux de la Cité Descartes : nous nettoyons les vitres à Champs-sur-Marne, de façon ponctuelle ou récurrente. Demandez votre devis gratuit.",
    reassurance=[("users", "Particuliers &amp; professionnels"), ("check", "Devis gratuit")],
    contexte_titre="Entre le château, la Marne et la Cité Descartes",
    contexte=[
        "Champs-sur-Marne réunit des paysages très différents : le bourg ancien autour du château et de son parc, les quartiers résidentiels qui descendent vers la Marne, et la Cité Descartes, pôle d'enseignement et de recherche aux bâtiments largement vitrés.",
        "Chez les particuliers, on trouve aussi bien des maisons anciennes aux fenêtres traditionnelles que des résidences récentes avec balcons. Les logements loués aux étudiants et aux jeunes actifs du secteur demandent souvent un nettoyage de vitres entre deux locataires.",
    ],
    situations=[
        "Fenêtres de maisons anciennes près du château",
        "Vitres de logements entre deux locations",
        "Résidences récentes avec balcons",
        "Locaux professionnels très vitrés",
        "Humidité et voile près des bords de Marne",
    ],
    exemples=[
        ("home", "Maison du bourg",
         "Fenêtres traditionnelles, parfois à petits bois, nettoyées carreau par carreau avec les cadres et les appuis."),
        ("file", "Logement entre deux locataires",
         "Toutes les vitres, cadres et rails remis en état avant l'état des lieux d'entrée, à une date convenue avec vous."),
        ("office", "Locaux professionnels",
         "Vitres d'accueil, de bureaux et cloisons vitrées, avec un passage ponctuel ou récurrent au moment qui vous arrange."),
    ],
    secteurs_texte="Dans tous les quartiers de la commune :",
    secteurs=["Bourg et abords du château", "Quartiers des bords de Marne", "Cité Descartes"],
    voisines=["Noisiel", "Torcy", "Noisy-le-Grand", "Émerainville", "Croissy-Beaubourg", "Gournay-sur-Marne"],
    faq=[
        ("Propriétaire bailleur, pouvez-vous intervenir entre deux locataires ?",
         "Oui. Donnez-nous la date de l'état des lieux et les modalités d'accès au logement : les vitres sont nettoyées avant l'arrivée du nouveau locataire."),
        ("Nettoyez-vous les fenêtres à petits bois ?",
         "Oui, carreau par carreau, avec des produits adaptés aux menuiseries anciennes et sans forcer sur les joints et les mastics."),
        ("Les établissements de la Cité Descartes peuvent-ils faire appel à vous ?",
         "Oui, pour les vitres accessibles depuis le sol, l'intérieur ou les terrasses. Pour les façades en hauteur, nous étudions la configuration au cas par cas lors du devis."),
    ],
    cta_texte="Maison, logement en location ou locaux : décrivez vos vitres et recevez rapidement un devis gratuit et sans engagement.",
)

PONTAULT = _v(
    "pontault-combault", "Pontault-Combault", "77340", *SM,
    description="Nettoyage de vitres à Pontault-Combault : pavillons, vérandas, appartements et commerces. Devis gratuit.",
    lead="Pavillons, vérandas, appartements et commerces : nous nettoyons les vitres dans tout Pontault-Combault, de façon ponctuelle ou plusieurs fois par an. Demandez votre devis gratuit.",
    reassurance=[("veranda", "Pavillons et vérandas"), ("check", "Devis gratuit")],
    contexte_titre="Une ville de pavillons et de jardins",
    contexte=[
        "Pontault-Combault est une ville très largement pavillonnaire : maisons sur deux niveaux, jardins, vérandas ajoutées à l'arrière et baies coulissantes donnant sur la terrasse. Ce sont des logements où les vitres sont nombreuses et réparties sur plusieurs façades.",
        "Les arbres des jardins et des espaces boisés voisins apportent pollen au printemps et feuilles à l'automne, qui se déposent sur les vitres, les toitures de véranda et les rebords. Le long des grands axes, les commerces et les zones d'activités ont, eux, des vitrines exposées à la poussière de la circulation.",
    ],
    situations=[
        "Vérandas à l'arrière des pavillons",
        "Baies coulissantes sur terrasse",
        "Pollen et feuilles sur les vitres et les rebords",
        "Vitrines de commerces le long des grands axes",
        "Grand nettoyage de printemps",
    ],
    exemples=[
        ("home", "Pavillon sur deux niveaux",
         "Toutes les fenêtres, intérieur et extérieur, baie sur terrasse, rails et cadres, en une seule visite."),
        ("veranda", "Véranda à l'arrière",
         "Parois vitrées et montants nettoyés des deux côtés. La toiture vitrée est traitée quand son accès le permet, vérifié lors du devis."),
        ("shop", "Commerce en bord de route",
         "Vitrine et porte d'entrée nettoyées de façon ponctuelle ou récurrente, au moment qui vous arrange."),
    ],
    secteurs_texte="Dans toute la ville :",
    secteurs=["Pontault", "Combault", "Quartiers pavillonnaires"],
    voisines=["Roissy-en-Brie", "Émerainville", "Lésigny", "Ozoir-la-Ferrière", "Le Plessis-Trévise", "Croissy-Beaubourg"],
    faq=[
        ("À quelle période nettoyer les vitres d'une maison avec jardin ?",
         "Idéalement après la saison du pollen, à la fin du printemps, puis à l'automne après la chute des feuilles. Deux passages par an conviennent à la plupart des pavillons."),
        ("Pouvez-vous nettoyer le toit de ma véranda ?",
         "Souvent oui, selon sa hauteur et son accès. Nous le vérifions lors du devis, avec des photos si vous le souhaitez, avant de confirmer l'intervention."),
        ("Proposez-vous des passages réguliers ?",
         "Oui. Vous pouvez demander un passage unique ou plusieurs passages dans l'année, à la fréquence qui vous convient."),
    ],
    cta_texte="Indiquez le nombre de fenêtres, la présence d'une véranda et l'accès : vous recevez rapidement un devis gratuit et sans engagement.",
)

MEAUX = _v(
    "meaux", "Meaux", "77100", *SM,
    description="Nettoyage de vitres à Meaux : maisons du centre historique, pavillons, appartements et commerces. Devis gratuit.",
    lead="Du centre historique aux quartiers résidentiels, nous nettoyons les vitres des maisons, appartements et commerces de Meaux. Demandez votre devis gratuit.",
    reassurance=[("home", "Centre historique et pavillons"), ("check", "Devis gratuit")],
    contexte_titre="Une ville ancienne au bord de la Marne",
    contexte=[
        "Autour de la cathédrale et de la cité épiscopale, le centre de Meaux compte de nombreuses maisons et immeubles anciens, avec des fenêtres hautes, parfois à petits carreaux, et des menuiseries en bois qu'il faut traiter avec précaution. Les rues commerçantes du centre ont des vitrines exposées au passage.",
        "La Marne traverse la ville et apporte son humidité aux quartiers proches de l'eau. Plus loin du centre, les quartiers pavillonnaires et les résidences en étage complètent une ville aux bâtiments très variés.",
    ],
    situations=[
        "Fenêtres anciennes du centre historique",
        "Vitrines des rues commerçantes",
        "Voile d'humidité près de la Marne",
        "Pavillons avec baies sur jardin",
        "Appartements en étage avec balcons",
    ],
    exemples=[
        ("home", "Maison ancienne du centre",
         "Fenêtres hautes et petits carreaux nettoyés un par un, avec des produits adaptés au bois et sans forcer sur les joints."),
        ("shop", "Vitrine de centre-ville",
         "Vitrine et porte d'entrée nettoyées de façon ponctuelle ou récurrente, au moment qui vous arrange."),
        ("building", "Appartement avec balcon",
         "Fenêtres, porte-fenêtre et vitres de balcon, intérieur et extérieur accessible, depuis le logement."),
    ],
    secteurs_texte="Dans tous les quartiers de Meaux :",
    secteurs=["Centre historique", "Bords de Marne", "Quartiers résidentiels"],
    voisines=["Trilport", "Nanteuil-lès-Meaux", "Villenoy", "Crégy-lès-Meaux", "Mareuil-lès-Meaux", "Chauconin-Neufmontiers"],
    faq=[
        ("Intervenez-vous à Meaux alors que votre siège est à Lagny ?",
         "Oui. Meaux est à une vingtaine de minutes de notre siège. Nous regroupons souvent plusieurs interventions dans le secteur pour vous proposer un créneau rapidement."),
        ("Nettoyez-vous les fenêtres anciennes à petits carreaux ?",
         "Oui, carreau par carreau, à l'intérieur et à l'extérieur, avec des produits adaptés aux menuiseries en bois."),
        ("Les commerçants peuvent-ils avoir un passage chaque semaine ?",
         "Oui. Le passage peut être ponctuel ou récurrent, chaque semaine, tous les quinze jours ou chaque mois, au moment qui vous arrange."),
    ],
    cta_texte="Décrivez vos vitres et votre quartier : nous vous répondons rapidement avec un devis gratuit et sans engagement.",
)

NEUILLY_MARNE = _v(
    "neuilly-sur-marne", "Neuilly-sur-Marne", "93330", *SSD,
    description="Nettoyage de vitres à Neuilly-sur-Marne : pavillons, résidences et commerces, des bords de Marne au centre-ville. Devis gratuit.",
    lead="Pavillons des bords de Marne, résidences et commerces : nous nettoyons les vitres dans tout Neuilly-sur-Marne, à quelques minutes de notre siège. Demandez votre devis gratuit.",
    reassurance=[("drop", "Habitués des bords de Marne"), ("check", "Devis gratuit")],
    contexte_titre="Des pavillons et des résidences le long de la Marne",
    contexte=[
        "Neuilly-sur-Marne s'étire le long de la rivière, avec une forte part de pavillons et de maisons avec jardin, ainsi que des résidences en étage autour du centre-ville. Les maisons proches de l'eau ont souvent de grandes baies orientées vers le jardin ou la rivière.",
        "L'humidité de la Marne et les brumes du matin déposent un voile qui retient la poussière sur les vitres. Les jardins et les grands espaces verts de la commune apportent en plus pollen et feuilles selon la saison.",
    ],
    situations=[
        "Voile d'humidité sur les vitres proches de la Marne",
        "Baies sur jardin dans les pavillons",
        "Vitres de balcon dans les résidences du centre",
        "Vérandas et toitures vitrées",
        "Vitrines de commerces de proximité",
    ],
    exemples=[
        ("home", "Pavillon près de la Marne",
         "Baies, fenêtres et porte vitrée, intérieur et extérieur, avec les rails et les cadres où l'humidité laisse des dépôts."),
        ("building", "Appartement en résidence",
         "Fenêtres et portes-fenêtres nettoyées des deux côtés, vitres de balcon comprises."),
        ("veranda", "Véranda sur jardin",
         "Parois vitrées et montants, côté jardin et côté intérieur, avec vérification de l'accès à la toiture lors du devis."),
    ],
    secteurs_texte="Des bords de Marne au centre-ville :",
    secteurs=["Centre-ville", "Bords de Marne", "Quartiers pavillonnaires"],
    voisines=["Neuilly-Plaisance", "Noisy-le-Grand", "Gournay-sur-Marne", "Chelles", "Gagny"],
    faq=[
        ("Pourquoi mes vitres se salissent-elles plus vite près de la rivière ?",
         "L'humidité de la Marne laisse un voile sur lequel la poussière accroche. Près de l'eau, un passage tous les trois ou quatre mois garde des vitres claires."),
        ("Intervenez-vous rapidement à Neuilly-sur-Marne ?",
         "Oui, la commune est à quelques minutes de notre siège de Lagny-sur-Marne, ce qui nous permet de proposer des créneaux rapides."),
        ("Nettoyez-vous les rails et les cadres ?",
         "Oui. Les rails des baies coulissantes sont aspirés et essuyés, et les cadres nettoyés en même temps que les vitres."),
    ],
    cta_texte="Indiquez votre quartier et les vitres à nettoyer : vous recevez rapidement un devis gratuit et sans engagement.",
)

CHAMPIGNY = _v(
    "champigny-sur-marne", "Champigny-sur-Marne", "94500", *VDM,
    description="Nettoyage de vitres à Champigny-sur-Marne : pavillons, maisons en meulière, appartements et commerces. Devis gratuit.",
    lead="Maisons en meulière, pavillons, appartements et commerces : nous nettoyons les vitres dans tout Champigny-sur-Marne. Demandez votre devis gratuit.",
    reassurance=[("home", "Pavillons et maisons en meulière"), ("check", "Devis gratuit")],
    contexte_titre="Une grande ville des bords de Marne",
    contexte=[
        "Champigny-sur-Marne est l'une des villes les plus peuplées du Val-de-Marne. Une grande partie de son territoire est occupée par des pavillons et des maisons en meulière, typiques de l'est parisien, avec leurs fenêtres à deux battants, leurs vérandas et leurs jardins.",
        "Le long de la Marne, les quartiers proches de l'eau connaissent humidité et brumes. Ailleurs, les grands ensembles et les résidences en étage ont des fenêtres nombreuses, et les rues commerçantes du centre des vitrines exposées au passage.",
    ],
    situations=[
        "Fenêtres à deux battants de maisons en meulière",
        "Vérandas et baies sur jardin",
        "Appartements en étage avec balcons",
        "Vitrines du centre-ville",
        "Vitres à remettre en état avant une vente ou une location",
    ],
    exemples=[
        ("home", "Maison en meulière",
         "Fenêtres à deux battants sur plusieurs niveaux, intérieur et extérieur, avec les cadres et les appuis."),
        ("building", "Appartement en étage",
         "Fenêtres et porte-fenêtre nettoyées des deux côtés depuis l'intérieur, vitres de balcon comprises."),
        ("shop", "Commerce de quartier",
         "Vitrine et porte d'entrée, avec un passage ponctuel ou récurrent au moment qui vous arrange."),
    ],
    secteurs_texte="Dans tous les quartiers de Champigny :",
    secteurs=["Centre-ville", "Bords de Marne", "Cœuilly et le plateau"],
    voisines=["Saint-Maur-des-Fossés", "Joinville-le-Pont", "Bry-sur-Marne", "Villiers-sur-Marne", "Chennevières-sur-Marne", "Le Plessis-Trévise"],
    faq=[
        ("Nettoyez-vous les maisons sur plusieurs niveaux ?",
         "Oui. Les vitres d'étage sont nettoyées depuis l'intérieur quand l'ouverture le permet, ou avec une perche pour les vitres fixes accessibles depuis le sol."),
        ("Puis-je bénéficier de l'avance immédiate à Champigny ?",
         "Oui, comme partout où nous intervenons, si vous êtes un particulier et que les vitres sont celles de votre domicile. Vous ne payez alors que la moitié de la prestation."),
        ("Intervenez-vous dans les grands ensembles ?",
         "Oui, pour les vitres de votre appartement, nettoyées depuis l'intérieur. Les parties communes d'immeuble relèvent d'un devis professionnel séparé."),
    ],
    cta_texte="Maison, appartement ou commerce : décrivez vos vitres et recevez rapidement un devis gratuit et sans engagement.",
)

PERREUX = _v(
    "le-perreux-sur-marne", "Le Perreux-sur-Marne", "94170", *VDM,
    description="Nettoyage de vitres au Perreux-sur-Marne : villas, maisons bourgeoises, vérandas et appartements. Devis gratuit.",
    lead="Villas, maisons bourgeoises, vérandas et appartements : nous nettoyons les vitres au Perreux-sur-Marne avec le soin que demandent les menuiseries anciennes. Demandez votre devis gratuit.",
    h1="Nettoyage de vitres au Perreux-sur-Marne",
    title="Nettoyage de vitres au Perreux-sur-Marne (94170) | Balayo Vitres",
    alt="Nettoyage de vitres à la raclette, intervention Balayo Vitres au Perreux-sur-Marne",
    contexte_eyebrow="Les vitres au Perreux-sur-Marne",
    situations_titre="Les demandes que nous recevons le plus souvent au Perreux",
    exemples_titre="Trois interventions types au Perreux-sur-Marne",
    secteurs_titre="Votre laveur de vitres au Perreux-sur-Marne",
    faq_titre="Questions fréquentes au Perreux-sur-Marne",
    cta_titre="Un devis pour vos vitres au Perreux-sur-Marne ?",
    reassurance=[("home", "Villas et maisons anciennes"), ("check", "Devis gratuit")],
    contexte_titre="Des villas et des maisons de caractère au bord de l'eau",
    contexte=[
        "Le Perreux-sur-Marne est connu pour ses villas et ses maisons bourgeoises de la fin du XIXe et du début du XXe siècle, en meulière ou en pierre, avec bow-windows, vérandas, marquises et fenêtres à petits bois. Ces menuiseries anciennes se nettoient à la main, carreau par carreau.",
        "Le long des bords de Marne, l'humidité et les arbres des jardins laissent voile, pollen et feuilles sur les vitres. Les immeubles du centre et les commerces de l'avenue principale complètent les demandes.",
    ],
    situations=[
        "Fenêtres à petits bois de villas anciennes",
        "Bow-windows et vérandas",
        "Marquises et verrières d'entrée",
        "Voile d'humidité près des bords de Marne",
        "Appartements du centre avec balcons",
    ],
    exemples=[
        ("home", "Villa en meulière",
         "Fenêtres à petits bois, bow-window et porte d'entrée vitrée, nettoyés carreau par carreau avec les cadres."),
        ("veranda", "Véranda ancienne",
         "Parois et montants nettoyés avec précaution sur les structures anciennes, côté jardin et côté intérieur."),
        ("building", "Appartement du centre",
         "Fenêtres et portes-fenêtres des deux côtés, vitres de balcon comprises."),
    ],
    secteurs_texte="Dans toute la commune :",
    secteurs=["Centre-ville", "Bords de Marne", "Quartiers résidentiels"],
    voisines=["Nogent-sur-Marne", "Bry-sur-Marne", "Neuilly-Plaisance", "Fontenay-sous-Bois", "Champigny-sur-Marne"],
    faq=[
        ("Pouvez-vous nettoyer des fenêtres anciennes sans les abîmer ?",
         "Oui. Les menuiseries anciennes sont nettoyées à la main, avec des produits adaptés au bois et sans forcer sur les mastics, les joints et les ferrures."),
        ("Nettoyez-vous les marquises et les verrières d'entrée ?",
         "Oui, quand elles sont accessibles en sécurité. Nous vérifions leur hauteur et leur accès lors du devis, avec des photos si vous le souhaitez."),
        ("Combien de passages par an pour une villa avec jardin ?",
         "Deux passages, au printemps et à l'automne, conviennent à la plupart des maisons. Près de l'eau, un troisième passage peut être utile."),
    ],
    cta_texte="Villa, maison ou appartement : décrivez vos vitres et recevez rapidement un devis gratuit et sans engagement.",
)

NOGENT = _v(
    "nogent-sur-marne", "Nogent-sur-Marne", "94130", *VDM,
    description="Nettoyage de vitres à Nogent-sur-Marne : appartements à balcons, villas, vérandas et commerces. Devis gratuit.",
    lead="Appartements à balcons, villas, vérandas et commerces : nous nettoyons les vitres à Nogent-sur-Marne, des coteaux aux bords de Marne. Demandez votre devis gratuit.",
    reassurance=[("building", "Appartements et villas"), ("check", "Devis gratuit")],
    contexte_titre="Une ville en coteau, entre le bois et la Marne",
    contexte=[
        "Nogent-sur-Marne descend en coteau du bois de Vincennes jusqu'à la Marne. Les immeubles du centre, souvent anciens, ont de hautes fenêtres et des balcons, tandis que les villas des quartiers résidentiels ont vérandas, bow-windows et grandes baies tournées vers la vue.",
        "La proximité du bois apporte pollen et feuilles, et celle de la rivière une humidité qui ternit vite les vitres. Les commerces de la Grande Rue et du centre ont, eux, des vitrines très exposées au passage.",
    ],
    situations=[
        "Hautes fenêtres et balcons d'immeubles anciens",
        "Grandes baies orientées vers la vue",
        "Vérandas et bow-windows de villas",
        "Pollen du bois au printemps",
        "Vitrines de commerces du centre",
    ],
    exemples=[
        ("building", "Appartement ancien à balcon",
         "Hautes fenêtres à deux battants et porte-fenêtre, nettoyées des deux côtés en ouvrant chaque battant."),
        ("bay", "Villa à grandes baies",
         "Baies vitrées, fenêtres d'étage et véranda, intérieur et extérieur, avec les rails et les cadres."),
        ("shop", "Boutique du centre",
         "Vitrine et porte d'entrée, avec un passage ponctuel ou récurrent au moment qui vous arrange."),
    ],
    secteurs_texte="Des coteaux aux bords de l'eau :",
    secteurs=["Centre et Grande Rue", "Coteaux résidentiels", "Bords de Marne"],
    voisines=["Le Perreux-sur-Marne", "Fontenay-sous-Bois", "Joinville-le-Pont", "Champigny-sur-Marne", "Vincennes"],
    faq=[
        ("Intervenez-vous dans les étages sans ascenseur ?",
         "Oui. Notre matériel se porte à la main dans les escaliers. Indiquez l'étage et la présence d'un ascenseur pour que le temps d'intervention soit bien estimé."),
        ("Les vitres donnant sur le vide sont-elles nettoyées côté extérieur ?",
         "Oui, quand elles s'ouvrent vers l'intérieur ou qu'elles sont accessibles depuis un balcon. Pour les vitres fixes en hauteur, nous étudions l'accès lors du devis."),
        ("À quelle saison faire nettoyer ses vitres près du bois ?",
         "Après la saison du pollen, à la fin du printemps, puis à l'automne. C'est le rythme le plus efficace près du bois de Vincennes."),
    ],
    cta_texte="Précisez l'étage, le nombre de fenêtres et l'accès : vous recevez rapidement un devis gratuit et sans engagement.",
)

FONTENAY = _v(
    "fontenay-sous-bois", "Fontenay-sous-Bois", "94120", *VDM,
    description="Nettoyage de vitres à Fontenay-sous-Bois : maisons, appartements, commerces et bureaux du Val de Fontenay. Devis gratuit.",
    lead="Maisons, appartements, commerces et bureaux du Val de Fontenay : nous nettoyons les vitres des particuliers comme des entreprises à Fontenay-sous-Bois. Demandez votre devis gratuit.",
    reassurance=[("office", "Logements et bureaux"), ("check", "Devis gratuit")],
    contexte_titre="Une ville résidentielle avec un grand pôle de bureaux",
    contexte=[
        "Fontenay-sous-Bois associe un centre ancien, des quartiers pavillonnaires en coteau et le quartier d'affaires du Val de Fontenay, avec ses immeubles de bureaux aux façades largement vitrées. Les besoins y sont donc très variés, du pavillon familial au hall d'entreprise.",
        "Côté bois de Vincennes, les maisons et les immeubles reçoivent beaucoup de pollen au printemps. Côté bureaux, l'image de l'accueil et des parois vitrées compte autant que la propreté des vitres de travail.",
    ],
    situations=[
        "Pavillons sur les coteaux",
        "Appartements avec balcons",
        "Halls et parois vitrées de bureaux",
        "Pollen du bois de Vincennes",
        "Vitrines de commerces du centre",
    ],
    exemples=[
        ("home", "Pavillon familial",
         "Fenêtres sur deux niveaux, baie sur jardin et porte vitrée, intérieur et extérieur, avec les rails et les cadres."),
        ("office", "Bureaux du Val de Fontenay",
         "Hall d'accueil, cloisons et vitres de bureaux, avec un passage ponctuel ou récurrent au moment qui vous arrange."),
        ("shop", "Commerce du centre",
         "Vitrine et porte d'entrée nettoyées selon l'exposition à la rue, avec facture."),
    ],
    secteurs_texte="Dans toute la ville :",
    secteurs=["Centre ancien", "Quartiers pavillonnaires", "Val de Fontenay"],
    voisines=["Vincennes", "Montreuil", "Rosny-sous-Bois", "Nogent-sur-Marne", "Le Perreux-sur-Marne", "Neuilly-Plaisance"],
    faq=[
        ("Intervenez-vous pour les entreprises du Val de Fontenay ?",
         "Oui, pour les vitres accessibles depuis le sol, l'intérieur et les terrasses. Le passage peut être ponctuel ou récurrent, au moment qui vous arrange."),
        ("Les entreprises ont-elles droit à l'avance immédiate ?",
         "Non. L'avance immédiate et le crédit d'impôt sont réservés aux particuliers, pour les vitres de leur domicile. Les entreprises reçoivent un devis et une facture classiques."),
        ("Combien de temps pour les vitres d'un pavillon ?",
         "En général une demi-journée pour un pavillon avec baie sur jardin. Le devis précise le temps prévu selon le nombre de vitres et leur accès."),
    ],
    cta_texte="Logement, commerce ou bureaux : décrivez vos vitres et recevez rapidement un devis gratuit et sans engagement.",
)

VILLES2 = [CHELLES, BUSSY, SERRIS, MONTEVRAIN, CHAMPS, PONTAULT, MEAUX,
           NEUILLY_MARNE, CHAMPIGNY, PERREUX, NOGENT, FONTENAY]

# Cartes affichées sur les pages département
CARTES = {
    "chelles": "Pavillons, résidences de la gare et bords de Marne, à dix minutes de notre siège.",
    "bussy-saint-georges": "Résidences récentes et grandes baies vitrées, commerces et bureaux.",
    "serris": "Immeubles du Val d'Europe, maisons avec terrasse et boutiques.",
    "montevrain": "Logements neufs, maisons et vérandas, commune voisine de Lagny.",
    "champs-sur-marne": "Maisons du bourg, logements en location et locaux de la Cité Descartes.",
    "pontault-combault": "Pavillons, vérandas et commerces des grands axes.",
    "meaux": "Centre historique, bords de Marne et quartiers résidentiels.",
    "neuilly-sur-marne": "Pavillons des bords de Marne et résidences du centre.",
    "champigny-sur-marne": "Maisons en meulière, pavillons, appartements et commerces.",
    "le-perreux-sur-marne": "Villas anciennes, bow-windows et vérandas.",
    "nogent-sur-marne": "Appartements à balcons, villas sur les coteaux et boutiques.",
    "fontenay-sous-bois": "Pavillons, appartements et bureaux du Val de Fontenay.",
}
