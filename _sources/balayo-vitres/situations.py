"""Pages par situation (après travaux, baies et vérandas, vitrines, état des lieux)
et guides pratiques. Mêmes règles de vocabulaire que le reste du site."""
from layout import (
    icon, check_list, section_head, faq_block, faq_schema, cta_final, steps_block,
    breadcrumb_html, breadcrumb_schema, business_schema, service_schema, page,
)
from build import write, hero, paragraphs, ai_box, OFFRE, GLASS_PRO, COURT

# ------------------------------------------------------------------ situations
SITUATIONS = [
    {
        "path": "/nettoyage-vitres-apres-travaux",
        "nav": "Vitres après travaux",
        "title": "Nettoyage de vitres après travaux et fin de chantier | Balayo Vitres",
        "description": "Nettoyage de vitres après travaux en Île-de-France : plâtre, peinture, colle et étiquettes retirés sans rayer le verre. Particuliers et professionnels. Devis gratuit.",
        "eyebrow": "Après travaux · fin de chantier",
        "h1": "Nettoyage de vitres après travaux",
        "lead": "Plâtre, peinture, mastic, colle d'étiquettes : nous remettons vos vitres en état après une rénovation ou à la livraison d'un logement neuf, sans rayer le verre. Demandez votre devis gratuit.",
        "reassurance": [("sparkle", "Sans rayer le verre"), ("users", "Particuliers &amp; professionnels")],
        "alt": "Laveur de vitres passant la raclette sur une grande vitre après des travaux",
        "pro": False,
        "intro_titre": "Des vitres qui demandent une méthode à part",
        "intro": [
            "Après des travaux, les vitres ne sont pas simplement sales : elles portent des projections de plâtre et de peinture, des traces de mastic, des restes de ruban adhésif et d'étiquettes, et une poussière très fine qui raye si on la frotte à sec. Un lavage classique étale ces dépôts au lieu de les retirer.",
            "Nous commençons donc par dépoussiérer et ramollir les dépôts, puis nous les retirons un par un avec des outils adaptés au verre, avant le lavage complet des vitres, des cadres et des rails.",
        ],
        "liste_titre": "Ce que nous retirons",
        "liste": ["Projections de plâtre et d'enduit", "Gouttes et traces de peinture", "Mastic et silicone sur le verre", "Colle d'étiquettes et de ruban adhésif", "Poussière de ponçage dans les rails", "Traces de doigts et de chantier sur les cadres"],
        "etapes": [
            ("Dépoussiérage", "Les cadres, rails et vitres sont dépoussiérés à l'aspirateur avant tout contact, pour éviter que les grains de poussière ne rayent le verre."),
            ("Retrait des dépôts", "Plâtre, peinture et colle sont ramollis puis retirés avec des grattoirs à lame adaptés au verre, tenus à plat."),
            ("Lavage complet", "Vitres lavées à la raclette des deux côtés, cadres et appuis essuyés, rails nettoyés."),
            ("Contrôle", "Chaque vitre est vérifiée à contre-jour avant notre départ, pour reprendre les dernières traces."),
        ],
        "faq": [
            ("Le grattoir peut-il rayer mes vitres ?",
             "Non, s'il est utilisé correctement : lame neuve, tenue à plat, sur un verre mouillé et dépoussiéré. Pour les vitrages traités ou à couche spéciale, nous adaptons la méthode après vérification lors du devis."),
            ("Intervenez-vous à la livraison d'un logement neuf ?",
             "Oui. C'est une demande fréquente dans les quartiers neufs : les vitres sont livrées avec des traces de chantier et des étiquettes qu'il faut retirer avant l'emménagement."),
            ("Les entreprises du bâtiment peuvent-elles faire appel à vous ?",
             "Oui, pour la fin de chantier avant la remise des clés. Le devis est établi sur mesure, selon la surface vitrée et la date de livraison."),
        ],
        "cta_titre": "Des vitres à remettre en état après travaux ?",
        "cta_texte": "Décrivez les travaux réalisés, le nombre de vitres et la date souhaitée : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/nettoyage-baies-vitrees-verandas",
        "nav": "Baies vitrées et vérandas",
        "title": "Nettoyage de baies vitrées et de vérandas | Balayo Vitres",
        "description": "Nettoyage de baies vitrées, de vérandas et de rails coulissants en Île-de-France. Particuliers : vous ne payez que la moitié avec l'avance immédiate. Devis gratuit.",
        "eyebrow": "Particuliers · baies vitrées et vérandas",
        "h1": "Nettoyage de baies vitrées et de vérandas",
        "lead": "Grandes baies coulissantes, baies du sol au plafond, vérandas sur jardin : nous les nettoyons des deux côtés, rails et montants compris. Avec l'avance immédiate, vous ne payez que la moitié.",
        "reassurance": OFFRE,
        "alt": "Laveur de vitres nettoyant la véranda d'une maison avec jardin",
        "pro": False,
        "intro_titre": "Les plus grandes surfaces vitrées de la maison",
        "intro": [
            "Une baie vitrée ou une véranda concentre à elle seule une bonne partie des vitres d'une maison. Ce sont aussi les plus exposées : pluie, pollen, feuilles, déjections d'oiseaux et terre projetée depuis le jardin. Sur de grandes surfaces, la moindre trace se voit à contre-jour.",
            "Nous utilisons des raclettes larges et des perches pour couvrir toute la hauteur sans laisser de marques, et nous nettoyons les rails et les montants, où s'accumulent terre, feuilles et insectes.",
        ],
        "liste_titre": "Ce que comprend le nettoyage",
        "liste": ["Baies coulissantes, côté intérieur et côté extérieur", "Rails aspirés et essuyés", "Parois de véranda et montants", "Seuils et appuis", "Baies du sol au plafond", "Toiture de véranda, si l'accès le permet"],
        "etapes": [
            ("Rails et montants", "Les rails sont aspirés et les montants dépoussiérés en premier, pour que la saleté ne retombe pas sur le verre."),
            ("Vitrage", "Mouilleur puis raclette large, des deux côtés, en partant du haut, avec une perche pour les grandes hauteurs."),
            ("Toiture", "Pour la toiture de véranda, l'accès est vérifié lors du devis. Nous ne montons jamais sur un toit vitré."),
            ("Finitions", "Essuyage des bords, des joints et des seuils, contrôle à contre-jour."),
        ],
        "faq": [
            ("Nettoyez-vous le toit de la véranda ?",
             "Souvent oui, depuis le sol ou une échelle posée en sécurité, avec une perche. Nous ne montons jamais sur un toit vitré. L'accès est vérifié lors du devis, avec des photos si vous le souhaitez."),
            ("Comment éviter les traces sur une grande baie ?",
             "La méthode compte plus que le produit : une raclette large passée d'un seul geste, une eau propre changée souvent, et un essuyage des bords à la microfibre. C'est ce qui évite les marques visibles à contre-jour."),
            ("L'avance immédiate s'applique-t-elle aux vérandas ?",
             "Oui, si vous êtes un particulier et que la véranda fait partie de votre domicile. Vous ne payez que la moitié de la prestation."),
        ],
        "cta_titre": "Un devis pour vos baies vitrées ou votre véranda ?",
        "cta_texte": "Indiquez le nombre de baies, la taille de la véranda et l'accès à sa toiture : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/nettoyage-vitrines-commerces",
        "nav": "Vitrines de commerces",
        "title": "Nettoyage de vitrines de commerces en Île-de-France | Balayo Vitres",
        "description": "Nettoyage de vitrines de boutiques, restaurants, agences et cabinets en Île-de-France : passage ponctuel ou récurrent, au moment qui vous arrange. Devis gratuit.",
        "eyebrow": "Professionnels · vitrines",
        "h1": "Nettoyage de vitrines de commerces",
        "lead": "Boutiques, restaurants, agences, cabinets : nous nettoyons vos vitrines et portes vitrées de façon ponctuelle ou récurrente, au moment qui vous arrange. Demandez votre devis gratuit.",
        "reassurance": [("calendar", "Ponctuel ou récurrent"), ("clock", "Au moment qui vous arrange")],
        "alt": "Laveur de vitres nettoyant à la raclette la vitrine d'une boutique",
        "pro": True,
        "intro_titre": "Votre vitrine, c'est votre première impression",
        "intro": [
            "Une vitrine est vue par chaque passant avant même qu'il entre. Côté rue, elle reçoit la poussière de la circulation, la pluie et les traces de mains ; côté intérieur, la buée et les reflets de l'éclairage révèlent la moindre marque.",
            "Nous intervenons avant l'ouverture, pendant une heure creuse ou après la fermeture, selon ce qui gêne le moins votre activité, avec un rythme fixé ensemble : chaque semaine, tous les quinze jours ou chaque mois.",
        ],
        "liste_titre": "Ce que nous nettoyons",
        "liste": ["Vitrines côté rue et côté intérieur", "Portes d'entrée et poignées", "Enseignes vitrées accessibles", "Cloisons et comptoirs vitrés", "Vitrophanies, sans les abîmer", "Cadres et seuils"],
        "etapes": [
            ("Rythme", "Nous fixons ensemble la fréquence et le moment de passage, selon votre exposition à la rue et vos horaires."),
            ("Intervention", "Vitrine, porte et vitres intérieures nettoyées rapidement, sans gêner vos clients."),
            ("Facture", "Une facture à chaque passage ou chaque mois, selon ce qui vous arrange."),
        ],
        "faq": [
            ("À quelle fréquence nettoyer une vitrine ?",
             "Dans une rue passante, chaque semaine ou tous les quinze jours. Dans une rue calme ou une galerie, une fois par mois suffit souvent. Nous ajustons le rythme avec vous."),
            ("Pouvez-vous passer avant l'ouverture ?",
             "Oui. Nous intervenons au moment qui vous arrange : avant l'ouverture, pendant une heure creuse ou après la fermeture."),
            ("Les commerces ont-ils droit au crédit d'impôt ?",
             "Non. Le crédit d'impôt et l'avance immédiate sont réservés aux particuliers, pour les vitres de leur domicile. Les commerces reçoivent un devis et une facture classiques."),
        ],
        "cta_titre": "Un devis pour vos vitrines ?",
        "cta_texte": "Indiquez la taille de la vitrine, votre adresse et le rythme souhaité : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/nettoyage-vitres-etat-des-lieux",
        "nav": "Vitres pour un état des lieux",
        "title": "Nettoyage de vitres avant un état des lieux ou un déménagement | Balayo Vitres",
        "description": "Nettoyage de vitres avant un état des lieux, un déménagement ou une vente en Île-de-France. Fenêtres, cadres et rails compris. Devis gratuit.",
        "eyebrow": "Déménagement · état des lieux · vente",
        "h1": "Nettoyage de vitres avant un état des lieux",
        "lead": "Vous quittez votre logement, vous le mettez en vente ou vous accueillez un nouveau locataire ? Nous nettoyons toutes les vitres, cadres et rails à une date fixée avec vous. Demandez votre devis gratuit.",
        "reassurance": [("calendar", "À la date de votre choix"), ("check", "Cadres et rails compris")],
        "alt": "Baie vitrée coulissante couverte de produit de lavage avant le passage de la raclette",
        "pro": False,
        "intro_titre": "Les vitres, un point toujours vérifié",
        "intro": [
            "Lors d'un état des lieux de sortie, les vitres, les cadres et les rails font partie des points que l'on regarde systématiquement. Des traces ou des rails encrassés peuvent donner lieu à une retenue sur le dépôt de garantie. Pour une vente, des vitres nettes rendent les pièces plus lumineuses lors des visites et sur les photos.",
            "Nous intervenons une fois le logement vidé, ou juste avant les photos et les visites, à une date fixée avec vous : toutes les vitres, intérieur et extérieur accessible, avec les cadres, les appuis et les rails.",
        ],
        "liste_titre": "Ce que comprend l'intervention",
        "liste": ["Toutes les fenêtres et portes-fenêtres", "Baies vitrées et rails", "Cadres, appuis et rebords", "Vitres de balcon", "Fenêtres de toit accessibles", "Porte d'entrée vitrée"],
        "etapes": [
            ("Date", "Vous nous donnez la date de l'état des lieux ou des visites : nous planifions l'intervention quelques jours avant."),
            ("Nettoyage", "Toutes les vitres, cadres et rails sont nettoyés, logement vide ou meublé."),
            ("Contrôle", "Vérification à contre-jour, pour que rien ne ressorte le jour de l'état des lieux."),
        ],
        "faq": [
            ("Pouvez-vous intervenir dans un logement vide ?",
             "Oui. C'est même le plus simple : toutes les fenêtres sont accessibles. Il suffit de nous remettre les clés ou d'être présent au début de l'intervention."),
            ("Locataire, puis-je bénéficier de l'avance immédiate ?",
             "Oui, si le logement est votre résidence au moment de l'intervention : vous ne payez alors que la moitié. Pour un propriétaire qui fait nettoyer un logement mis en location, l'avance immédiate ne s'applique pas."),
            ("Faites-vous aussi le reste du ménage ?",
             "Ce site est consacré aux vitres. Pour le ménage complet du logement, précisez-le dans votre demande : nous vous orienterons."),
        ],
        "cta_titre": "Un état des lieux ou une vente en vue ?",
        "cta_texte": "Indiquez la date, la commune et le nombre de fenêtres : vous recevez rapidement un devis gratuit et sans engagement.",
    },
]

# ------------------------------------------------------------------ guides
GUIDES = [
    {
        "path": "/guide-avance-immediate-nettoyage-vitres",
        "nav": "L'avance immédiate expliquée",
        "title": "Avance immédiate pour le nettoyage de vitres : comment ça marche | Balayo Vitres",
        "description": "Avance immédiate du crédit d'impôt pour le nettoyage de vitres : qui y a droit, comment l'activer et combien vous payez vraiment. Guide simple.",
        "eyebrow": "Guide · avance immédiate",
        "h1": "Avance immédiate pour le nettoyage de vitres&nbsp;: comment ça marche",
        "lead": "Le nettoyage des vitres de votre domicile ouvre droit à un crédit d'impôt de 50 %. Avec l'avance immédiate, il est déduit tout de suite : vous ne payez que la moitié. Voici comment ça fonctionne.",
        "ai": True,
        "sections": [
            ("Qu'est-ce que l'avance immédiate ?", [
                "Les services à la personne réalisés à domicile, dont le nettoyage de vitres, ouvrent droit à un crédit d'impôt de 50 % des sommes payées. Sans avance immédiate, vous payez la totalité, puis l'État vous rembourse l'année suivante, après votre déclaration de revenus.",
                "L'avance immédiate supprime cette attente : la part prise en charge par l'État est déduite au moment du paiement. Vous ne payez que votre moitié, et l'Urssaf verse l'autre moitié à la coopérative Unipros, qui la reverse à Balayo.",
            ]),
            ("Qui peut en bénéficier ?", [
                "Les particuliers, pour des vitres nettoyées à leur domicile, résidence principale ou secondaire, qu'ils soient propriétaires ou locataires. Il n'est pas nécessaire d'être imposable : le crédit d'impôt bénéficie aussi aux foyers non imposables.",
                "Les entreprises, commerces et bureaux n'y ont pas droit, pas plus qu'un propriétaire qui fait nettoyer un logement qu'il loue à quelqu'un d'autre.",
            ]),
            ("Comment l'activer ?", [
                "Il suffit de nous le signaler lors de votre demande de devis. L'inscription se fait une seule fois, depuis votre espace client Unipros : la demande est transmise à l'Urssaf, qui vous envoie un courriel pour activer votre compte en ligne. Pensez à vérifier vos courriers indésirables, et à indiquer vos nom et prénom exactement comme sur votre avis d'imposition.",
                "Après chaque intervention, l'Urssaf vous envoie une demande de paiement par courriel. Vous avez 48 heures pour la valider ou la contester ; sans réponse, elle est validée automatiquement. L'Urssaf prélève alors seulement 50 % du montant sur votre compte. Le service est gratuit pour vous.",
            ]),
            ("Pourquoi Unipros apparaît sur votre facture ?", [
                "Balayo est membre de la coopérative <a href='https://unipros.coop/' class='text-link' target='_blank' rel='noopener'>Unipros</a>, organisme de services à la personne déclaré auprès de l'État (n° SAP850484650). C'est par elle que passent vos devis, vos factures et votre inscription à l'avance immédiate.",
                "Pour vous, c'est une garantie : le dispositif est géré par une coopérative spécialisée, qui vérifie que chaque prestation est bien éligible au crédit d'impôt.",
            ]),
            ("Un exemple concret", [
                "Pour une prestation à 90 €, l'avance immédiate déduit 45 € : vous payez 45 €. Vous n'avez rien à avancer et rien à attendre l'année suivante. Les sommes sont simplement reportées automatiquement sur votre déclaration de revenus.",
            ]),
        ],
        "faq": [
            ("Faut-il être imposable pour en profiter ?",
             "Non. Il s'agit d'un crédit d'impôt, pas d'une réduction : il bénéficie aussi aux foyers non imposables."),
            ("Y a-t-il un plafond ?",
             "Oui, les dépenses de services à la personne sont retenues dans la limite d'un plafond annuel fixé par la loi. Un nettoyage de vitres ponctuel ou récurrent reste très loin de ce plafond."),
            ("Puis-je encore payer par chèque ou en CESU ?",
             "Une fois inscrit à l'avance immédiate, vos factures se règlent par prélèvement de l'Urssaf : chèques, espèces, cartes et CESU ne sont plus acceptés pour ces factures. Seul un éventuel acompte sur devis peut être payé de façon classique."),
            ("Est-ce que je dois déclarer quelque chose ?",
             "Les montants sont transmis par l'Urssaf et préremplis sur votre déclaration de revenus. Il suffit de vérifier qu'ils sont bien reportés."),
        ],
    },
    {
        "path": "/pourquoi-vitres-traces",
        "nav": "Pourquoi les vitres gardent des traces",
        "title": "Pourquoi mes vitres gardent-elles des traces ? | Balayo Vitres",
        "description": "Traces, auréoles, voile gras : les causes les plus fréquentes des vitres qui restent sales après le lavage, et comment obtenir des vitres sans traces.",
        "eyebrow": "Guide · vitres sans traces",
        "h1": "Pourquoi mes vitres gardent-elles des traces ?",
        "lead": "Vous venez de laver vos vitres et, dès que le soleil tourne, les traces réapparaissent ? Voici les causes les plus courantes, et ce qui fait la différence pour un résultat sans traces.",
        "ai": False,
        "sections": [
            ("Trop de produit", [
                "C'est la cause la plus fréquente. Un produit trop dosé laisse un film qui sèche en auréoles et attire la poussière. Quelques gouttes de liquide vaisselle dans un seau d'eau tiède suffisent : c'est ce que les laveurs de vitres utilisent le plus souvent.",
            ]),
            ("Une eau sale ou calcaire", [
                "Une eau qui n'est pas changée redépose la saleté sur le verre. En Île-de-France, l'eau est souvent calcaire : si elle sèche sur la vitre avant d'être retirée, elle laisse des points blancs. Il faut travailler vite et retirer l'eau avant qu'elle sèche.",
            ]),
            ("Le soleil en plein sur la vitre", [
                "Une vitre chauffée par le soleil sèche trop vite et garde les marques. Mieux vaut laver côté ombre, le matin ou en fin de journée.",
            ]),
            ("Le chiffon au lieu de la raclette", [
                "Un chiffon ou du papier déplace l'eau sale plus qu'il ne la retire, et laisse des peluches. La raclette retire l'eau en un seul geste ; la microfibre ne sert qu'à essuyer les bords et les cadres.",
            ]),
            ("Les cadres et les rails oubliés", [
                "Si les cadres et les rails ne sont pas nettoyés avant, la saleté coule sur le verre propre au premier mouvement. On commence toujours par dépoussiérer les cadres, puis on lave le verre.",
            ]),
            ("Le voile gras côté intérieur", [
                "Près d'une cuisine, d'une cheminée ou dans un logement où l'on a fumé, un film gras se dépose côté intérieur. Il faut un dégraissage avant le lavage, sinon la raclette ne fait que l'étaler.",
            ]),
        ],
        "faq": [
            ("Le vinaigre blanc est-il efficace ?",
             "Oui contre le calcaire, dilué dans l'eau. Mais il ne remplace pas une bonne raclette et une eau propre, et il ne faut pas l'utiliser pur sur les joints et les menuiseries."),
            ("Pourquoi les traces n'apparaissent qu'à contre-jour ?",
             "Le film laissé par le produit ou l'eau calcaire est presque invisible de face. À contre-jour, la lumière rasante le révèle. C'est pour cela que nous contrôlons chaque vitre à contre-jour avant de partir."),
            ("Faire appel à un professionnel coûte-t-il cher ?",
             "Pour les particuliers, avec l'avance immédiate, vous ne payez que la moitié de la prestation, et vous n'avez ni matériel ni temps à y consacrer."),
        ],
    },
    {
        "path": "/frequence-nettoyage-vitres",
        "nav": "À quelle fréquence laver ses vitres",
        "title": "À quelle fréquence faire nettoyer ses vitres ? | Balayo Vitres",
        "description": "Maison, appartement, véranda, vitrine ou bureaux : à quelle fréquence nettoyer ses vitres, et à quelle saison. Les repères d'un laveur de vitres.",
        "eyebrow": "Guide · fréquence",
        "h1": "À quelle fréquence faire nettoyer ses vitres ?",
        "lead": "Il n'y a pas de règle unique : tout dépend de votre logement, de son environnement et de l'usage des pièces. Voici les repères que nous donnons à nos clients en Île-de-France.",
        "ai": False,
        "sections": [
            ("Maison avec jardin", [
                "Deux passages par an conviennent à la plupart des maisons : à la fin du printemps, après la saison du pollen, et à l'automne, après la chute des feuilles. Avec beaucoup d'arbres autour, un troisième passage en été peut être utile.",
            ]),
            ("Appartement en ville", [
                "En ville, la poussière de la circulation se dépose plus vite côté rue. Deux à quatre passages par an selon l'étage et l'exposition : les étages bas, au-dessus d'une rue passante, se salissent plus vite que les étages élevés côté cour.",
            ]),
            ("Près de l'eau ou d'un bois", [
                "Au bord de la Marne ou de la Seine, l'humidité laisse un voile sur lequel la poussière accroche. Près d'un bois, le pollen se dépose en couche jaune au printemps. Dans ces cas, un passage tous les trois ou quatre mois garde des vitres claires.",
            ]),
            ("Véranda", [
                "La toiture d'une véranda reçoit feuilles, pollen et déjections d'oiseaux. Deux à trois passages par an évitent que les dépôts ne s'incrustent et ne laissent des traces durables.",
            ]),
            ("Vitrine de commerce", [
                "Dans une rue passante, chaque semaine ou tous les quinze jours. Dans une rue calme ou une galerie, une fois par mois suffit souvent.",
            ]),
            ("Bureaux", [
                "Les vitres de l'accueil et les portes d'entrée se nettoient souvent chaque mois, les vitres des bureaux tous les deux ou trois mois. Le rythme se fixe selon l'image que vous voulez donner et la fréquentation.",
            ]),
        ],
        "faq": [
            ("Quelle est la meilleure saison pour nettoyer ses vitres ?",
             "La fin du printemps, une fois le pollen retombé, et l'automne, après la chute des feuilles. Laver juste avant la saison du pollen oblige souvent à recommencer quelques semaines plus tard."),
            ("Peut-on nettoyer les vitres en hiver ?",
             "Oui, hors gel. Un passage en hiver est même utile pour profiter au maximum de la lumière pendant les journées courtes."),
            ("Proposez-vous des passages réguliers ?",
             "Oui. Le passage peut être ponctuel ou récurrent, à la fréquence qui vous convient, pour les particuliers comme pour les professionnels."),
        ],
    },
]


def _liens_situations(sauf):
    return " · ".join(f'<a href="{s["path"]}" class="text-link">{s["nav"]}</a>' for s in SITUATIONS if s["path"] != sauf)


def situation_page(s):
    path = s["path"]
    parent = ("Professionnels", "/nettoyage-vitres-professionnels") if s["pro"] else ("Particuliers", "/nettoyage-vitres-particuliers")
    crumbs = [("Accueil", "/"), parent, (s["nav"], path)]
    glass = {"glass": GLASS_PRO} if s["pro"] else {}
    if s["pro"]:
        reassurance = s["reassurance"] + [OFFRE[0]]
    elif s["reassurance"] is OFFRE:
        reassurance = OFFRE + [("check", "Devis gratuit")]
    else:
        reassurance = s["reassurance"][:1] + OFFRE
    body = f"""{breadcrumb_html(crumbs)}
{hero(s['eyebrow'], s['h1'], s['lead'], reassurance[:3], alt=s['alt'], path=path, **glass)}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">{s['nav']}</span>
        <h2>{s['intro_titre']}</h2>
{paragraphs(s['intro'])}
      </div>
      <div>
        <h3 style="margin-bottom:16px;">{s['liste_titre']}</h3>
        {check_list(s['liste'])}
      </div>
    </div>
  </section>

{steps_block(s['etapes'], eyebrow="Notre méthode", title="Comment nous procédons")}

{'' if s['pro'] else ai_box("Particuliers : vous ne payez que la moitié", COURT, etapes=False, alt=False)}

  <section>
    <div class="container">
      <div class="cross-link-box">
        <p><strong>Autres situations :</strong> {_liens_situations(path)}. Nous intervenons dans toute l'Île-de-France : consultez nos <a href="/zones-d-intervention" class="text-link">zones d'intervention</a>.</p>
      </div>
    </div>
  </section>

{faq_block(s['faq'], title="Questions fréquentes")}

{cta_final(s['cta_titre'], s['cta_texte'])}
"""
    schemas = [business_schema(), service_schema(s["h1"], "Île-de-France"), breadcrumb_schema(crumbs), faq_schema(s["faq"])]
    write(path, page(path, s["title"], s["description"], body, schemas))


def guide_page(g):
    path = g["path"]
    crumbs = [("Accueil", "/"), ("Guides", "/guides"), (g["nav"], path)]
    sections = "\n".join(f"""      <h2>{t}</h2>
{paragraphs(ps)}""" for t, ps in g["sections"])
    autres = " · ".join(f'<a href="{x["path"]}" class="text-link">{x["nav"]}</a>' for x in GUIDES if x["path"] != path)
    body = f"""{breadcrumb_html(crumbs)}
{hero(g['eyebrow'], g['h1'], g['lead'], OFFRE + [("check", "Devis gratuit")], image=False, path=path)}

  <section class="section-tint">
    <div class="container article">
{sections}
    </div>
  </section>

{ai_box() if g['ai'] else ''}

  <section>
    <div class="container">
      <div class="cross-link-box">
        <p><strong>Autres guides :</strong> {autres}. Voir aussi le <a href="/nettoyage-vitres-particuliers" class="text-link">nettoyage de vitres pour les particuliers</a>.</p>
      </div>
    </div>
  </section>

{faq_block(g['faq'], title="Questions fréquentes")}

{cta_final("Envie de vitres nettes sans y passer votre week-end ?")}
"""
    article = {
        "@context": "https://schema.org", "@type": "Article", "headline": g["h1"],
        "description": g["description"], "inLanguage": "fr-FR",
        "author": {"@type": "Organization", "name": "Balayo Vitres"},
        "publisher": {"@type": "Organization", "name": "Balayo Vitres"},
    }
    schemas = [article, breadcrumb_schema(crumbs), faq_schema(g["faq"])]
    write(path, page(path, g["title"], g["description"], body, schemas))


def guides_index():
    path = "/guides"
    crumbs = [("Accueil", "/"), ("Guides", path)]
    cartes = "\n".join(f"""        <a class="city-card" href="{g['path']}">
          <span class="dept">Guide</span>
          <h3>{g['h1']}</h3>
          <p>{g['description'].split('.')[0]}.</p>
        </a>""" for g in GUIDES)
    body = f"""{breadcrumb_html(crumbs)}
{hero("Guides", "Nos guides sur le nettoyage de vitres", "Avance immédiate, traces, fréquence : nos réponses aux questions que l'on nous pose le plus souvent.", OFFRE + [("check", "Devis gratuit")], image=False, path=path)}

  <section class="section-tint">
    <div class="container">
      <div class="city-grid">
{cartes}
      </div>
    </div>
  </section>

{cta_final("Une question sur vos vitres ?")}
"""
    write(path, page(path, "Guides sur le nettoyage de vitres | Balayo Vitres",
                     "Nos guides sur le nettoyage de vitres : avance immédiate du crédit d'impôt, vitres sans traces, fréquence de nettoyage.",
                     body, [breadcrumb_schema(crumbs)]))


def all_situations():
    for s in SITUATIONS:
        situation_page(s)
    for g in GUIDES:
        guide_page(g)
    guides_index()


URLS = [s["path"] for s in SITUATIONS] + ["/guides"] + [g["path"] for g in GUIDES]
