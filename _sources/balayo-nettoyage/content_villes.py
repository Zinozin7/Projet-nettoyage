"""Contenu des pages ville (site nettoyage généraliste). Chaque ville comporte au moins
3 éléments propres à son tissu local. Code postal dans le titre.
Mêmes règles de vocabulaire que les pages département."""


def _ville(slug, nom, cp, dept_slug, dept_nom, dept_dans, **k):
    d = {
        "slug": slug, "nom": nom, "cp": cp,
        "dept_slug": dept_slug, "dept_nom": dept_nom, "dept_dans": dept_dans,
        "title": f"Ménage et nettoyage à {nom} ({cp}) : −50 % avec l'avance immédiate | Balayo",
        "h1": f"Entreprise de nettoyage à {nom}",
        "alt": "",
        "exemples_titre": f"Trois interventions types à {nom}",
        "exemples_intro": "Chaque devis est établi au forfait, après échange sur votre situation.",
        "faq_titre": f"Questions fréquentes à {nom}",
        "cta_titre": f"Un devis pour un nettoyage à {nom} ?",
        "cta_texte": "Indiquez votre adresse, la surface et le type de ménage : vous recevez rapidement un devis gratuit et sans engagement.",
        "liens": [],
    }
    d.update(k)
    d["faq"] = d["faq"] + [(
        f"Avez-vous une femme de ménage disponible à {nom} ?",
        f"Nous intervenons à {nom} pour un ménage ponctuel ou régulier, avec notre matériel et nos produits. Avec l'avance immédiate, vous ne payez que la moitié du prix.")]
    return d


LAGNY = _ville(
    "lagny-sur-marne", "Lagny-sur-Marne", "77400", "seine-et-marne", "Seine-et-Marne", "en Seine-et-Marne",
    description="Entreprise de nettoyage basée à Lagny-sur-Marne : ménage à domicile, remise en état, bureaux et commerces. Particuliers : vous ne payez que la moitié. Devis gratuit.",
    eyebrow="Lagny-sur-Marne · 77400 · notre siège",
    lead="Notre siège est à Lagny : nous intervenons dans toute la ville, du centre ancien aux quartiers pavillonnaires, souvent avec des créneaux rapides. Particuliers et professionnels, demandez votre devis gratuit.",
    reassurance=[("pin", "Entreprise basée à Lagny")],
    carte="Notre siège : centre ancien, bords de Marne et pavillons.",
    contexte_eyebrow="Le ménage à Lagny-sur-Marne",
    contexte_titre="Une ville que nous connaissons rue par rue",
    contexte=["Lagny-sur-Marne mêle sur un petit territoire des maisons anciennes autour de l'église Notre-Dame-des-Ardents, des immeubles de centre-ville au-dessus des commerces, des pavillons avec jardin sur les hauteurs et des résidences récentes. Comme nous sommes installés sur place, un ménage chaque semaine ou un passage rapide avant une échéance s'organise facilement."],
    situations_titre="Les demandes les plus fréquentes à Lagny",
    situations=["Ménage régulier dans les pavillons avec jardin", "Remise en état d'appartements du centre avant un état des lieux", "Entretien des commerces et bureaux du centre-ville"],
    exemples=[
        ("home", "Pavillon sur les hauteurs", "Ménage complet chaque quinzaine : cuisine, salles de bains, sols et poussières, avec la terre du jardin qui rentre par la baie."),
        ("key", "Appartement du centre", "Remise en état juste avant l'état des lieux : placards, cuisine, salle de bains et sols, dans un immeuble sans ascenseur."),
        ("shop", "Commerce du centre-ville", "Entretien du magasin avant l'ouverture, au rythme fixé avec le commerçant, avec facture."),
    ],
    secteurs_titre="Tous les quartiers de Lagny-sur-Marne",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Centre ancien", "Bords de Marne", "Quartier de la gare", "Saint-Jean", "Orly-Parc", "Les hauteurs"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Thorigny-sur-Marne", "Pomponne", "Saint-Thibault-des-Vignes", "Montévrain", "Chanteloup-en-Brie", "Dampmart"],
    faq=[
        ("Pouvez-vous intervenir rapidement à Lagny ?", "Notre siège est sur place : les créneaux y sont plus faciles à trouver. Indiquez la date souhaitée dans votre demande."),
        ("Combien coûte un ménage à Lagny-sur-Marne ?", "Nous travaillons au forfait selon la surface : par exemple 200 € pour un studio de 20 m², soit 100 € avec l'avance immédiate."),
    ],
    liens=[("Torcy", "torcy"), ("Chelles", "chelles")],
)

TORCY = _ville(
    "torcy", "Torcy", "77200", "seine-et-marne", "Seine-et-Marne", "en Seine-et-Marne",
    description="Ménage à domicile, remise en état et entretien de bureaux à Torcy (77200), à quelques minutes de notre siège. Particuliers : −50 % avec l'avance immédiate.",
    eyebrow="Torcy · 77200 · à côté de notre siège",
    lead="Torcy est à quelques minutes de Lagny-sur-Marne : maisons de ville, petits collectifs, bureaux et services de la sous-préfecture. Demandez votre devis gratuit.",
    reassurance=[("pin", "À quelques minutes de notre siège")],
    carte="Maisons de ville, petits collectifs et bureaux.",
    contexte_eyebrow="Le ménage à Torcy",
    contexte_titre="Une ville de quartiers très différents",
    contexte=["Torcy a été construite par quartiers : le vieux bourg, l'Arche Guédon et ses petits collectifs autour du centre commercial, Beauregard, les Coteaux et leurs maisons de ville, et les bureaux et services de la sous-préfecture près de la gare. La base de loisirs de Vaires-Torcy attire aussi de nombreuses familles en résidence."],
    situations_titre="Les demandes les plus fréquentes à Torcy",
    situations=["Ménage régulier dans les maisons de ville", "Remise en état d'appartements entre deux locataires", "Entretien de bureaux près de la gare"],
    exemples=[
        ("home", "Maison de ville aux Coteaux", "Ménage complet chaque semaine, avec la cuisine et la salle de bains en priorité."),
        ("key", "Appartement à l'Arche Guédon", "Remise en état avant l'état des lieux de sortie : cuisine dégraissée, salle de bains détartrée, sols et placards."),
        ("office", "Bureaux près de la gare", "Entretien des bureaux et des sanitaires deux fois par semaine, tôt le matin."),
    ],
    secteurs_titre="Tous les quartiers de Torcy",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Vieux Torcy", "Arche Guédon", "Beauregard", "Les Coteaux", "Le Mail", "Quartier de la gare"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Noisiel", "Lognes", "Champs-sur-Marne", "Collégien", "Bussy-Saint-Georges", "Lagny-sur-Marne"],
    faq=[
        ("Intervenez-vous dans les copropriétés de Torcy ?", "Oui, dans les appartements et, à la demande du syndic, dans les parties communes."),
        ("Proposez-vous un ménage chaque semaine ?", "Oui, Torcy est à quelques minutes de notre siège : un passage régulier s'organise facilement."),
    ],
    liens=[("Lagny-sur-Marne", "lagny-sur-marne")],
)

CHELLES = _ville(
    "chelles", "Chelles", "77500", "seine-et-marne", "Seine-et-Marne", "en Seine-et-Marne",
    description="Ménage à domicile, remise en état et entretien de locaux à Chelles (77500). Particuliers : vous ne payez que la moitié avec l'avance immédiate. Devis gratuit.",
    eyebrow="Chelles · 77500",
    lead="Pavillons, résidences proches de la gare et commerces du centre : nous intervenons dans tout Chelles, pour un ménage ponctuel ou régulier, sur devis gratuit.",
    reassurance=[("pin", "Tout Chelles")],
    carte="Pavillons, résidences proches de la gare et commerces.",
    contexte_eyebrow="Le ménage à Chelles",
    contexte_titre="La plus grande ville de l'ouest du département",
    contexte=["Chelles s'étend des bords de Marne aux hauteurs du Mont Guichet. Les quartiers pavillonnaires y sont nombreux, avec des maisons familiales sur deux niveaux, et les résidences se concentrent autour de la gare et du centre, près de l'ancienne abbaye. Beaucoup d'habitants travaillent à Paris : le ménage régulier y est une demande fréquente."],
    situations_titre="Les demandes les plus fréquentes à Chelles",
    situations=["Ménage chaque semaine pour les familles qui travaillent", "Remise en état d'appartements près de la gare", "Entretien des commerces du centre"],
    exemples=[
        ("home", "Maison familiale", "Ménage complet chaque semaine : chambres, salle de bains, cuisine et pièce de vie."),
        ("key", "Résidence près de la gare", "Remise en état d'un deux-pièces avant la remise des clés au propriétaire."),
        ("shop", "Commerce du centre", "Entretien de la boutique et de la réserve, au rythme fixé avec le gérant."),
    ],
    secteurs_titre="Tous les quartiers de Chelles",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Centre et abbaye", "Quartier de la gare", "Chantereine", "Les Coudreaux", "Mont Guichet", "Bords de Marne"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Vaires-sur-Marne", "Brou-sur-Chantereine", "Courtry", "Montfermeil", "Gournay-sur-Marne", "Thorigny-sur-Marne"],
    faq=[
        ("Combien coûte un ménage à Chelles ?", "Nous travaillons au forfait selon la surface : par exemple 200 € pour un studio de 20 m², soit 100 € avec l'avance immédiate."),
        ("Intervenez-vous le samedi ?", "Selon les disponibilités, oui. Indiquez vos préférences dans votre demande de devis."),
    ],
    liens=[("Lagny-sur-Marne", "lagny-sur-marne"), ("Noisy-le-Grand", "noisy-le-grand")],
)

NOISY = _ville(
    "noisy-le-grand", "Noisy-le-Grand", "93160", "seine-saint-denis", "Seine-Saint-Denis", "en Seine-Saint-Denis",
    description="Ménage à domicile, remise en état et entretien de bureaux à Noisy-le-Grand (93160), du Mont d'Est aux bords de Marne. Particuliers : −50 % avec l'avance immédiate.",
    eyebrow="Noisy-le-Grand · 93160",
    lead="Du quartier d'affaires du Mont d'Est aux pavillons des bords de Marne, nous intervenons dans tout Noisy-le-Grand, pour les particuliers comme pour les entreprises.",
    reassurance=[("pin", "Proche de notre siège")],
    carte="Mont d'Est, bords de Marne et pavillons.",
    contexte_eyebrow="Le nettoyage à Noisy-le-Grand",
    contexte_titre="Une ville entre quartier d'affaires et bords de Marne",
    contexte=["Noisy-le-Grand réunit le quartier d'affaires du Mont d'Est et ses tours de bureaux, des ensembles d'habitation emblématiques comme les Espaces d'Abraxas, des résidences récentes et de nombreux pavillons vers Champy et les bords de Marne. Nous y entretenons aussi bien des bureaux que des appartements et des maisons."],
    situations_titre="Les demandes les plus fréquentes à Noisy-le-Grand",
    situations=["Entretien de bureaux au Mont d'Est", "Ménage régulier dans les résidences", "Remise en état avant un état des lieux"],
    exemples=[
        ("office", "Bureaux au Mont d'Est", "Entretien des postes, salles de réunion et sanitaires, tôt le matin, plusieurs fois par semaine."),
        ("home", "Pavillon vers les bords de Marne", "Grand ménage de la maison, puis un passage chaque quinzaine."),
        ("key", "Appartement en résidence", "Remise en état complète avant l'état des lieux de sortie."),
    ],
    secteurs_titre="Tous les quartiers de Noisy-le-Grand",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Mont d'Est", "Centre-ville", "Champy", "Les Richardets", "Pavé Neuf", "Bords de Marne"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Gournay-sur-Marne", "Neuilly-sur-Marne", "Champs-sur-Marne", "Bry-sur-Marne", "Villiers-sur-Marne", "Chelles"],
    faq=[
        ("Nettoyez-vous les bureaux du Mont d'Est ?", "Oui, avec un rythme fixé ensemble et une facture à chaque passage. L'accès aux immeubles est organisé avec vous."),
        ("Intervenez-vous rapidement à Noisy-le-Grand ?", "Noisy-le-Grand est proche de notre siège de Lagny-sur-Marne : les créneaux y sont plus faciles à trouver."),
    ],
    liens=[("Montreuil", "montreuil"), ("Chelles", "chelles")],
)

MONTREUIL = _ville(
    "montreuil", "Montreuil", "93100", "seine-saint-denis", "Seine-Saint-Denis", "en Seine-Saint-Denis",
    description="Ménage à domicile, remise en état et entretien de bureaux à Montreuil (93100) : appartements anciens, lofts et ateliers. Particuliers : −50 % avec l'avance immédiate.",
    eyebrow="Montreuil · 93100",
    lead="Appartements anciens, lofts du Bas-Montreuil, bureaux et commerces : nous intervenons dans tout Montreuil, pour un ménage ponctuel ou régulier, sur devis gratuit.",
    reassurance=[("pin", "Tout Montreuil")],
    carte="Appartements anciens, lofts et bureaux.",
    contexte_eyebrow="Le ménage à Montreuil",
    contexte_titre="Des lofts aux pavillons du Haut-Montreuil",
    contexte=["Aux portes de Paris, le Bas-Montreuil compte d'anciens ateliers transformés en lofts et de nombreux immeubles anciens, tandis que le Haut-Montreuil est plus résidentiel, avec ses pavillons, ses résidences et le quartier des Murs à pêches. Les grands volumes des lofts et les sols anciens demandent une méthode adaptée."],
    situations_titre="Les demandes les plus fréquentes à Montreuil",
    situations=["Ménage de lofts et de grands volumes", "Remise en état d'appartements anciens", "Entretien de bureaux et d'ateliers"],
    exemples=[
        ("home", "Loft du Bas-Montreuil", "Ménage complet d'un grand volume ouvert : cuisine, salle d'eau, sols et poussières en hauteur accessibles."),
        ("key", "Appartement ancien", "Remise en état avant un état des lieux, parquets nettoyés sans les détremper."),
        ("office", "Bureaux près de la Croix-de-Chavaux", "Entretien des bureaux et de la cuisine partagée, chaque semaine."),
    ],
    secteurs_titre="Tous les quartiers de Montreuil",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Bas-Montreuil", "Croix-de-Chavaux", "Centre-ville", "Murs à pêches", "Bel-Air", "Montreau"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Bagnolet", "Vincennes", "Fontenay-sous-Bois", "Rosny-sous-Bois", "Romainville", "Paris 20e"],
    faq=[
        ("Nettoyez-vous les lofts et les grands volumes ?", "Oui. Le devis est établi au forfait selon la surface et la hauteur des espaces."),
        ("Intervenez-vous dans les immeubles sans ascenseur ?", "Oui, notre matériel est adapté aux escaliers. Précisez l'étage dans votre demande."),
    ],
    liens=[("Vincennes", "vincennes"), ("Noisy-le-Grand", "noisy-le-grand")],
)

CRETEIL = _ville(
    "creteil", "Créteil", "94000", "val-de-marne", "Val-de-Marne", "dans le Val-de-Marne",
    description="Ménage à domicile, remise en état et entretien de bureaux à Créteil (94000) : résidences autour du lac, Mont-Mesly, bureaux. Particuliers : −50 % avec l'avance immédiate.",
    eyebrow="Créteil · 94000",
    lead="Résidences autour du lac, quartiers du Mont-Mesly et des Bordières, bureaux de la préfecture : nous intervenons dans tout Créteil, sur devis gratuit.",
    reassurance=[("pin", "Tout Créteil")],
    carte="Résidences autour du lac, Mont-Mesly et bureaux.",
    contexte_eyebrow="Le nettoyage à Créteil",
    contexte_titre="Une ville de résidences et de bureaux",
    contexte=["Préfecture du Val-de-Marne, Créteil compte de grandes résidences autour du lac et dans le quartier des Choux, des quartiers pavillonnaires comme les Bordières, l'université, l'hôpital et de nombreux bureaux. Avec beaucoup d'étudiants et de locataires, la remise en état entre deux occupants est une demande fréquente."],
    situations_titre="Les demandes les plus fréquentes à Créteil",
    situations=["Remise en état entre deux locataires", "Ménage régulier dans les résidences", "Entretien de bureaux et de cabinets"],
    exemples=[
        ("key", "Studio près de l'université", "Remise en état avant l'arrivée d'un nouvel étudiant : cuisine, salle d'eau, sols et placards."),
        ("home", "Appartement familial au bord du lac", "Ménage chaque semaine, cuisine et salles de bains en priorité."),
        ("office", "Cabinet près de la préfecture", "Entretien de la salle d'attente, des bureaux et des sanitaires, avant l'ouverture."),
    ],
    secteurs_titre="Tous les quartiers de Créteil",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Créteil-Village", "Le Lac", "Les Choux", "Mont-Mesly", "Les Bordières", "Pointe du Lac"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Maisons-Alfort", "Saint-Maur-des-Fossés", "Bonneuil-sur-Marne", "Alfortville", "Choisy-le-Roi", "Sucy-en-Brie"],
    faq=[
        ("Faites-vous le ménage des logements étudiants ?", "Oui, studios et colocations, ponctuellement ou entre deux locataires."),
        ("Entretenez-vous les cabinets médicaux ?", "Oui, avec un rythme et des horaires fixés selon vos consultations."),
    ],
    liens=[("Saint-Maur-des-Fossés", "saint-maur-des-fosses"), ("Vincennes", "vincennes")],
)

VINCENNES = _ville(
    "vincennes", "Vincennes", "94300", "val-de-marne", "Val-de-Marne", "dans le Val-de-Marne",
    description="Ménage à domicile et remise en état d'appartements anciens à Vincennes (94300), près du château et du bois. Particuliers : −50 % avec l'avance immédiate.",
    eyebrow="Vincennes · 94300",
    lead="Appartements anciens près du château, immeubles en pierre de taille, commerces de la rue du Midi : nous intervenons dans tout Vincennes, sur devis gratuit.",
    reassurance=[("pin", "Tout Vincennes")],
    carte="Appartements anciens près du château et du bois.",
    contexte_eyebrow="Le ménage à Vincennes",
    contexte_titre="Des appartements anciens à entretenir avec méthode",
    contexte=["Vincennes est une ville dense, aux immeubles anciens en pierre et en brique, souvent sans ascenseur, avec parquets, cheminées et moulures. Les appartements familiaux y côtoient les commerces de la rue du Midi et des bureaux près de la mairie. Le ménage régulier y est très demandé par les familles qui travaillent."],
    situations_titre="Les demandes les plus fréquentes à Vincennes",
    situations=["Ménage chaque semaine dans les appartements familiaux", "Parquets anciens à entretenir sans les abîmer", "Remise en état avant une vente ou une location"],
    exemples=[
        ("home", "Appartement familial", "Ménage chaque semaine : chambres, salle de bains, cuisine et parquets."),
        ("key", "Appartement mis en vente", "Grand ménage avant les visites et les photos de l'agence."),
        ("shop", "Commerce de la rue du Midi", "Entretien de la boutique avant l'ouverture, au rythme fixé avec le commerçant."),
    ],
    secteurs_titre="Tous les quartiers de Vincennes",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["Centre-ville", "Château", "Rue du Midi", "Diderot", "Est", "Ouest"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Saint-Mandé", "Fontenay-sous-Bois", "Montreuil", "Nogent-sur-Marne", "Paris 12e", "Paris 20e"],
    faq=[
        ("Comment nettoyez-vous les parquets anciens ?", "Aspiration puis lavage avec une serpillière bien essorée et un produit adapté, sans détremper le bois."),
        ("Pouvez-vous venir chaque semaine ?", "Oui, le même jour chaque semaine, selon les disponibilités. L'avance immédiate s'applique à chaque passage."),
    ],
    liens=[("Montreuil", "montreuil"), ("Saint-Maur-des-Fossés", "saint-maur-des-fosses")],
)

SAINT_MAUR = _ville(
    "saint-maur-des-fosses", "Saint-Maur-des-Fossés", "94100", "val-de-marne", "Val-de-Marne", "dans le Val-de-Marne",
    description="Ménage à domicile et remise en état à Saint-Maur-des-Fossés (94100, 94210) : maisons bourgeoises et appartements. Particuliers : −50 % avec l'avance immédiate.",
    eyebrow="Saint-Maur-des-Fossés · 94100 · 94210",
    lead="Maisons bourgeoises, villas de la Varenne et appartements du centre : nous intervenons dans toute la boucle de la Marne, sur devis gratuit.",
    reassurance=[("pin", "Toute la boucle de la Marne")],
    carte="Maisons bourgeoises et appartements de la boucle de la Marne.",
    contexte_eyebrow="Le ménage à Saint-Maur-des-Fossés",
    contexte_titre="De grandes maisons dans la boucle de la Marne",
    contexte=["Saint-Maur-des-Fossés occupe presque toute une boucle de la Marne. On y trouve de grandes maisons bourgeoises et des villas à La Varenne-Saint-Hilaire et au Parc-Saint-Maur, souvent sur trois niveaux, et des appartements autour d'Adamville et des gares du RER A. Ces grandes surfaces se prêtent bien à un ménage régulier."],
    situations_titre="Les demandes les plus fréquentes à Saint-Maur",
    situations=["Ménage régulier dans les grandes maisons", "Grand ménage avant une réception ou une vente", "Remise en état d'appartements entre deux locataires"],
    exemples=[
        ("home", "Maison à La Varenne", "Ménage complet chaque semaine sur trois niveaux, cuisine et salles de bains en priorité."),
        ("sparkle", "Grand ménage de printemps", "Une intervention complète avant l'été : placards, plinthes, portes et sols de toute la maison."),
        ("key", "Appartement à Adamville", "Remise en état avant l'arrivée d'un nouveau locataire."),
    ],
    secteurs_titre="Tous les quartiers de Saint-Maur-des-Fossés",
    secteurs_texte="Nous intervenons partout dans la ville :",
    secteurs=["La Varenne-Saint-Hilaire", "Le Parc-Saint-Maur", "Adamville", "Saint-Maur-Créteil", "La Pie", "Champignol"],
    voisines_texte="Et dans les communes voisines :",
    voisines=["Joinville-le-Pont", "Champigny-sur-Marne", "Chennevières-sur-Marne", "Créteil", "Bonneuil-sur-Marne", "Le Perreux-sur-Marne"],
    faq=[
        ("Combien coûte le ménage d'une grande maison ?", "Le forfait dépend de la surface et de l'état. Avec l'avance immédiate, vous ne payez que la moitié du prix indiqué sur le devis."),
        ("Intervenez-vous à La Varenne (94210) ?", "Oui, dans tous les quartiers de Saint-Maur-des-Fossés, 94100 comme 94210."),
    ],
    liens=[("Créteil", "creteil"), ("Vincennes", "vincennes")],
)

VILLES = [LAGNY, TORCY, CHELLES, NOISY, MONTREUIL, CRETEIL, VINCENNES, SAINT_MAUR]
