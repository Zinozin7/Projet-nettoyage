"""Pages par situation (services). Mêmes règles de vocabulaire que le reste du site.

ai=True : encadré avance immédiate (ménage et remise en état à domicile, et nettoyage de terrasse
chez les particuliers : éligibilité confirmée par le gérant le 22/12/2026, à faire valider par écrit par Unipros ;
services confirmés éligibles via Unipros).
"""
from layout import (
    P_PART, P_PRO, P_ZONES, check_list, faq_block, faq_schema, cta_final, steps_block,
    breadcrumb_html, breadcrumb_schema, business_schema, service_schema, page,
)
from build import write, hero, paragraphs, ai_box, OFFRE, GLASS_PRO, COURT, PRIX_PLEIN, PRIX_AI

SITUATIONS = [
    {
        "path": "/nettoyage-appartement",
        "nav": "Nettoyage d'appartement",
        "title": "Nettoyage d'appartement en Île-de-France : −50 % | Balayo",
        "description": f"Nettoyage complet d'appartement en Île-de-France : cuisine, salle de bains, sols. Studio de 20 m² : {PRIX_PLEIN}, vous payez {PRIX_AI} avec l'avance immédiate.",
        "eyebrow": "Particuliers · appartements",
        "h1": "Nettoyage d'appartement",
        "lead": "Un appartement propre du sol au plafond, pour un grand ménage, un déménagement ou un état des lieux. Avec l'avance immédiate, vous ne payez que la moitié.",
        "reassurance": OFFRE,
        "pro": False, "ai": True,
        "intro_titre": "Un ménage complet, sans y passer votre week-end",
        "intro": [
            "Entre la cuisine à dégraisser, la salle de bains à détartrer et les sols à laver, un ménage complet d'appartement prend vite une journée. Nous traitons toutes les pièces en une seule intervention, avec notre matériel et nos produits, pour un résultat homogène, sans recoin oublié.",
            f"Nous travaillons au forfait, selon la surface et l'état du logement. Exemple : pour un studio de 20 m², comptez {PRIX_PLEIN}, soit {PRIX_AI} pour vous avec l'avance immédiate.",
        ],
        "liste_titre": "Ce que comprend l'intervention",
        "liste": ["Cuisine dégraissée, plan de travail et façades", "Salle de bains et WC détartrés", "Sols aspirés et lavés", "Poussières sur les meubles et les surfaces", "Portes, poignées, plinthes et interrupteurs", "Miroirs et surfaces vitrées intérieures"],
        "etapes": [
            ("Devis", "Vous nous indiquez la surface, le nombre de pièces et l'état du logement : le devis au forfait est gratuit."),
            ("Dépoussiérage", "Surfaces, meubles, plinthes, portes et interrupteurs, du haut vers le bas."),
            ("Pièces d'eau", "Cuisine et salle de bains nettoyées en profondeur : graisse, calcaire, joints."),
            ("Sols et contrôle", "Sols aspirés et lavés, puis vérification pièce par pièce avant notre départ."),
        ],
        "faq": [
            ("Combien coûte le nettoyage d'un appartement ?",
             f"Nous travaillons au forfait, selon la surface et l'état du logement. Pour un studio de 20 m², comptez {PRIX_PLEIN}, soit {PRIX_AI} pour vous avec l'avance immédiate du crédit d'impôt."),
            ("Dois-je être présent pendant le ménage ?",
             "Ce n'est pas obligatoire. Nous convenons ensemble de l'accès au logement lors de la prise de rendez-vous."),
            ("Faites-vous le ménage régulièrement ?",
             "Oui. Le ménage peut être ponctuel ou régulier (chaque semaine, tous les quinze jours, chaque mois). L'avance immédiate s'applique à chaque passage."),
        ],
        "cta_titre": "Un devis pour le ménage de votre appartement ?",
        "cta_texte": "Indiquez la surface, le nombre de pièces et votre commune : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/remise-en-etat-logement",
        "nav": "Remise en état avant état des lieux",
        "title": "Remise en état de logement avant état des lieux | Balayo",
        "description": f"Remise en état de logement avant un état des lieux, un déménagement ou une vente en Île-de-France. Particuliers : vous ne payez que la moitié avec l'avance immédiate.",
        "eyebrow": "Déménagement · état des lieux · vente",
        "h1": "Remise en état de logement avant état des lieux",
        "lead": "Vous rendez les clés, vous emménagez ou vous vendez : nous remettons le logement au propre, pièce par pièce. Avec l'avance immédiate, vous ne payez que la moitié.",
        "reassurance": OFFRE,
        "pro": False, "ai": True,
        "intro_titre": "Rendre un logement impeccable, le jour J",
        "intro": [
            "Un état des lieux de sortie se joue souvent sur des détails : graisse dans la hotte, calcaire dans la douche, traces sur les murs, poussière derrière les meubles. Après un déménagement, il reste rarement le temps et l'énergie de tout reprendre.",
            "Nous intervenons dans le logement vide, avant la remise des clés ou avant l'emménagement : cuisine, salle de bains, sols, placards et menuiseries sont nettoyés en une seule fois.",
        ],
        "liste_titre": "Ce que nous remettons au propre",
        "liste": ["Placards et rangements, intérieur et extérieur", "Hotte, plaques, four et réfrigérateur vides", "Douche, baignoire, lavabo et robinetterie", "Sols, plinthes et seuils", "Portes, poignées et interrupteurs", "Traces légères sur les murs lessivables"],
        "etapes": [
            ("Date", "Nous fixons l'intervention juste avant l'état des lieux ou la remise des clés."),
            ("Pièces d'eau", "Cuisine et salle de bains en profondeur : graisse, calcaire, joints."),
            ("Toutes les pièces", "Placards, menuiseries, plinthes et sols, du haut vers le bas."),
            ("Contrôle", "Vérification pièce par pièce, comme lors d'un état des lieux."),
        ],
        "faq": [
            ("Combien de temps avant l'état des lieux faut-il réserver ?",
             "Le plus tôt possible, idéalement une à deux semaines avant. Indiquez-nous la date de l'état des lieux dans votre demande de devis."),
            ("Le logement doit-il être vide ?",
             "C'est préférable : un logement vide permet de nettoyer les placards, derrière l'électroménager et dans les recoins."),
            ("Les propriétaires bailleurs peuvent-ils faire appel à vous ?",
             "Oui, entre deux locataires. Si le logement n'est pas votre domicile, l'avance immédiate ne s'applique pas : vous recevez un devis classique."),
        ],
        "cta_titre": "Un état des lieux bientôt ?",
        "cta_texte": "Indiquez la surface, la date de l'état des lieux et votre commune : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/nettoyage-apres-degat-des-eaux",
        "nav": "Nettoyage après dégât des eaux",
        "title": "Nettoyage après dégât des eaux en Île-de-France | Balayo",
        "description": "Nettoyage après dégât des eaux en Île-de-France : évacuation de l'eau, nettoyage des surfaces, assainissement. Particuliers, syndics et professionnels. Devis gratuit.",
        "eyebrow": "Sinistre · fuite · infiltration",
        "h1": "Nettoyage après dégât des eaux",
        "lead": "Fuite, canalisation percée, infiltration ou dégât venu du voisin : une fois la fuite réparée, nous nettoyons et assainissons les pièces touchées, rapidement, avant que l'humidité ne s'installe.",
        "reassurance": [("clock", "Intervention rapide"), ("users", "Particuliers &amp; professionnels")],
        "pro": False, "ai": False,
        "intro_titre": "L'humidité s'installe vite si rien n'est fait",
        "intro": [
            "L'eau qui reste piégée dans les sols, les plinthes et les meubles favorise les moisissures et les mauvaises odeurs en quelques jours. Plus le nettoyage est rapide, moins les dégâts s'étendent.",
            "Nous retirons l'eau stagnante, nettoyons les surfaces touchées en adaptant la méthode à chaque matériau, puis assainissons les pièces pour limiter les odeurs et les moisissures.",
        ],
        "liste_titre": "Ce que comprend l'intervention",
        "liste": ["Évacuation de l'eau stagnante", "Nettoyage des sols et des plinthes", "Nettoyage des meubles et surfaces touchés", "Assainissement des pièces", "Traitement des odeurs d'humidité", "Remise au propre avant les travaux ou l'expert"],
        "etapes": [
            ("Évaluation", "Description ou photos des pièces touchées : nous établissons un devis gratuit."),
            ("Évacuation", "Retrait de l'eau stagnante sur les sols et dans les zones accessibles."),
            ("Nettoyage", "Surfaces, sols et meubles nettoyés, avec une méthode adaptée à chaque matériau."),
            ("Assainissement", "Pièces assainies pour limiter odeurs et moisissures, puis contrôle final."),
        ],
        "faq": [
            ("Que faire avant votre arrivée ?",
             "Coupez l'arrivée d'eau si la source est accessible, coupez l'électricité des pièces touchées, prenez des photos pour votre assurance et contactez-nous."),
            ("Réparez-vous la fuite ?",
             "Non. Nous intervenons pour le nettoyage, une fois la fuite réparée par un plombier ou par le syndic."),
            ("Intervenez-vous dans les parties communes ?",
             "Oui, à la demande du syndic ou du gestionnaire de l'immeuble, et dans les locaux professionnels."),
        ],
        "cta_titre": "Un dégât des eaux chez vous ?",
        "cta_texte": "Décrivez les pièces touchées et votre commune, ou appelez-nous : vous recevez rapidement un devis gratuit.",
    },
    {
        "path": "/nettoyage-apres-incendie",
        "nav": "Nettoyage après incendie",
        "title": "Nettoyage après incendie : suie et odeurs de fumée | Balayo",
        "description": "Nettoyage après incendie en Île-de-France : suie, odeur de fumée, eau d'extinction. Logements, copropriétés et locaux professionnels. Devis gratuit.",
        "eyebrow": "Sinistre · suie · fumée",
        "h1": "Nettoyage après incendie",
        "lead": "Suie sur les murs, odeur de fumée, eau d'extinction : après un départ de feu, nous nettoyons le logement ou le local en profondeur pour le rendre de nouveau habitable.",
        "reassurance": [("shield", "Méthode adaptée à la suie"), ("users", "Particuliers &amp; professionnels")],
        "pro": False, "ai": False,
        "intro_titre": "La suie va bien au-delà de la pièce touchée",
        "intro": [
            "Portée par la fumée, la suie se dépose sur les murs, les plafonds, les meubles et jusque dans les pièces voisines. Frottée avec une éponge humide, elle s'étale et marque davantage : il faut une méthode adaptée.",
            "Nous retirons la suie à sec puis avec des produits adaptés à chaque surface, traitons l'odeur de fumée et nettoyons les zones mouillées par l'eau d'extinction.",
        ],
        "liste_titre": "Ce que comprend l'intervention",
        "liste": ["Retrait de la suie sur les surfaces dures", "Murs et plafonds lessivables", "Meubles, placards et électroménager", "Traitement de l'odeur de fumée", "Zones mouillées par l'eau d'extinction", "Sols, portes et menuiseries"],
        "etapes": [
            ("Évaluation", "Zones touchées par les flammes, la fumée et l'eau : nous établissons un devis gratuit."),
            ("Suie", "Retrait à sec puis nettoyage adapté à chaque surface, sans étaler la suie."),
            ("Odeurs", "Traitement de l'odeur de fumée dans les pièces touchées."),
            ("Contrôle", "Vérification complète avant la remise en état ou le retour dans les lieux."),
        ],
        "faq": [
            ("Peut-on nettoyer la suie soi-même ?",
             "Pour de petites traces, oui, à sec d'abord. Sur de grandes surfaces, une mauvaise méthode étale la suie et l'incruste : mieux vaut faire appel à un professionnel."),
            ("Faut-il attendre l'expert de l'assurance ?",
             "Il est conseillé de prendre des photos et de prévenir votre assurance avant le nettoyage. Nous pouvons intervenir dès que l'expert a constaté les dégâts."),
            ("Intervenez-vous pour les syndics et les bailleurs ?",
             "Oui : logements, parties communes et locaux professionnels."),
        ],
        "cta_titre": "Un logement à nettoyer après un incendie ?",
        "cta_texte": "Décrivez les pièces touchées et votre commune : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/nettoyage-diogene",
        "nav": "Nettoyage Diogène",
        "title": "Nettoyage de logement Diogène, en toute discrétion | Balayo",
        "description": "Nettoyage Diogène en Île-de-France : tri, débarras, nettoyage et désinfection d'un logement très encombré, en toute discrétion et sans jugement. Devis gratuit.",
        "eyebrow": "Logement encombré · discrétion",
        "h1": "Nettoyage Diogène",
        "lead": "Tri, débarras, nettoyage et désinfection d'un logement très encombré, en toute discrétion et sans jugement. À la demande de la personne, d'un proche, d'un bailleur ou d'un syndic.",
        "reassurance": [("shield", "Discrétion, sans jugement"), ("users", "Familles, bailleurs, syndics")],
        "pro": False, "ai": False,
        "rappel": True,
        "bloc": """  <section class="diog-band">
    <div class="container diog-grid">
      <div><strong>Sans jugement</strong><span>Ce n'est jamais une question de propreté personnelle. Nous sommes là pour aider.</span></div>
      <div><strong>Discrétion</strong><span>Nous restons discrets vis-à-vis du voisinage, du premier appel à la fin de l'intervention.</span></div>
      <div><strong>Rien n'est jeté sans accord</strong><span>Le tri se fait avec la personne ou ses proches avant toute évacuation.</span></div>
      <div><strong>Devis gratuit</strong><span>Un simple appel pour faire le point, sans engagement.</span></div>
    </div>
  </section>""",
        "intro_titre": "Bien plus qu'un grand ménage",
        "intro": [
            "Le syndrome de Diogène se traduit par une accumulation importante d'objets, de déchets ou de saletés dans un logement, souvent liée à l'isolement. Ce n'est jamais une question de propreté personnelle, et la situation devient vite impossible à gérer seul.",
            "Nous intervenons avec discrétion, en une ou plusieurs fois selon l'ampleur : tri, évacuation, nettoyage complet et désinfection, jusqu'à un logement de nouveau sain.",
        ],
        "liste_titre": "Ce que comprend l'intervention",
        "liste": ["Tri des objets avec la personne ou ses proches", "Débarras et évacuation des déchets", "Nettoyage complet des pièces", "Cuisine et sanitaires désinfectés", "Traitement des odeurs", "Remise en état avant relogement, vente ou location"],
        "etapes": [
            ("Échange et visite technique", "Nous échangeons sur la situation, puis venons voir le logement lors d'une visite technique, avec discrétion. Le devis gratuit est établi sur place ou juste après."),
            ("Tri et débarras", "Tri des objets à garder, évacuation des déchets en filière adaptée."),
            ("Nettoyage", "Sols, surfaces, cuisine et sanitaires nettoyés et désinfectés."),
            ("Suivi", "Une ou plusieurs interventions selon l'ampleur, jusqu'à un logement sain."),
        ],
        "faq": [
            ("Qui peut demander l'intervention ?",
             "La personne concernée, un proche, un tuteur, un bailleur ou un syndic. Nous restons discrets vis-à-vis du voisinage."),
            ("Faut-il une visite avant le devis ?",
             "Oui. Pour ce type d'intervention, nous faisons toujours une visite technique du logement : c'est ce qui permet un devis juste et une intervention bien préparée."),
            ("Combien de temps dure l'intervention ?",
             "Cela dépend du volume et de l'état du logement : de une journée à plusieurs interventions. La durée est estimée lors de la visite technique."),
            ("Les objets sont-ils tous jetés ?",
             "Non. Les objets à conserver sont triés avec la personne ou ses proches avant toute évacuation."),
            ("Je suis un proche : puis-je faire la demande à la place de la personne ?",
             "Oui. Beaucoup de demandes viennent d'un enfant, d'un frère ou d'une sœur, d'un tuteur. Nous en parlons d'abord avec vous, puis nous organisons l'intervention dans le respect de la personne."),
            ("Faut-il avoir honte d'appeler ?",
             "Non. Ces situations sont plus fréquentes qu'on ne le pense et ne sont jamais une question de propreté personnelle. Notre rôle est d'aider, sans jugement."),
        ],
        "cta_titre": "Une situation difficile à gérer ?",
        "cta_texte": "Laissez simplement votre nom et votre numéro : nous vous rappelons avec discrétion, sans jugement.",
    },
    {
        "path": "/nettoyage-terrasse",
        "nav": "Nettoyage de terrasse",
        "title": "Nettoyage de terrasse en Île-de-France : −50 % | Balayo",
        "description": "Nettoyage de terrasse en Île-de-France : haute pression adaptée au support, démoussage, joints, traitement anti-mousse. Particuliers : moitié prix avec l'avance immédiate. Devis gratuit.",
        "eyebrow": "Extérieurs · particuliers et professionnels",
        "h1": "Nettoyage de terrasse",
        "lead": "Mousse, traces noires, joints verdis, sol glissant : nous redonnons à votre terrasse son aspect d'origine, quel que soit le revêtement. Chez les particuliers, l'avance immédiate divise la facture par deux : 300 € facturés, 150 € de votre poche.",
        "reassurance": OFFRE,
        "pro": False, "ai": True, "prix": ("Exemple : facture de 300 €", "300 €", "150 €"),
        "note_ai": "Pour les particuliers, à leur domicile",
        "intro_titre": "Une terrasse propre, et qui ne glisse plus",
        "intro": [
            "Avec la pluie et l'ombre, une terrasse se couvre vite de mousse, de lichens et de traces noires. Au-delà de l'aspect, le sol devient glissant, et les joints se dégradent un peu plus à chaque hiver.",
            "Nous adaptons la méthode au revêtement : pression réglée pour le bois et la pierre tendre, brossage des joints, rinçage soigneux des abords. Sur demande, un traitement anti-mousse ralentit la repousse.",
        ],
        "liste_titre": "Ce que nous traitons",
        "liste": ["Dalles, carrelage et grès cérame", "Pierre naturelle et béton", "Terrasses en bois et lames composites", "Mousse, lichens et traces noires", "Joints encrassés ou verdis", "Traitement anti-mousse en option"],
        "etapes": [
            ("Devis", "Vous nous indiquez la surface, le revêtement et son état, photos à l'appui si possible : le devis est gratuit."),
            ("Préparation", "Mobilier déplacé, abords protégés, balayage des feuilles et des débris."),
            ("Nettoyage", "Haute pression réglée selon le support, démoussage et brossage des joints."),
            ("Rinçage et finition", "Rinçage complet, traitement anti-mousse si vous l'avez choisi, mobilier remis en place."),
        ],
        "faq": [
            ("La haute pression abîme-t-elle la terrasse ?",
             "Pas si elle est bien réglée. Nous adaptons la pression et la buse au revêtement : plus douce pour le bois, la pierre tendre et les joints fragiles, plus forte pour le béton."),
            ("L'avance immédiate s'applique-t-elle au nettoyage de terrasse ?",
             "Oui pour les particuliers, à leur domicile : vous ne réglez que la moitié de la facture, l'État prend en charge le reste. Exemple : pour une facture de 300 €, vous ne payez que 150 € de votre poche. Les professionnels reçoivent une facture classique."),
            ("Intervenez-vous pour les professionnels ?",
             "Oui : terrasses de restaurant et de café, cours d'immeuble, abords de commerce et parties extérieures de copropriété, en passage unique ou régulier."),
            ("À quelle fréquence faut-il nettoyer une terrasse ?",
             "En général une fois par an, de préférence au printemps ou en fin d'été. Une terrasse à l'ombre ou sous des arbres peut demander deux passages."),
        ],
        "cta_titre": "Un devis pour votre terrasse ?",
        "cta_texte": "Indiquez la surface, le revêtement et votre commune, et joignez une photo si vous le pouvez : vous recevez rapidement un devis gratuit.",
    },
    {
        "path": "/entretien-de-locaux-professionnels",
        "nav": "Entretien de locaux professionnels",
        "title": "Entretien de locaux professionnels et de bureaux | Balayo",
        "description": "Entretien de bureaux, commerces et cabinets en Île-de-France : passage ponctuel ou régulier, au moment qui vous arrange. Facture à chaque passage. Devis gratuit.",
        "eyebrow": "Professionnels · bureaux, commerces, cabinets",
        "h1": "Entretien de locaux professionnels",
        "lead": "Bureaux, commerces, cabinets : nous entretenons vos locaux au rythme qui vous convient, tôt le matin, en journée ou après la fermeture.",
        "reassurance": [("calendar", "Ponctuel ou régulier"), ("clock", "Au moment qui vous arrange")],
        "pro": True, "ai": False,
        "intro_titre": "Des locaux propres pour vos équipes et vos clients",
        "intro": [
            "Des bureaux entretenus, ce sont des équipes mieux installées et des clients bien accueillis. Poussière sur les postes de travail, cuisine partagée, sanitaires : ce sont les premiers endroits que l'on remarque.",
            "Nous définissons avec vous les surfaces, les tâches et la fréquence, puis nous intervenons au moment qui gêne le moins votre activité.",
        ],
        "liste_titre": "Ce que nous entretenons",
        "liste": ["Postes de travail et bureaux", "Salles de réunion et accueil", "Cuisine et espace de pause", "Sanitaires", "Sols aspirés et lavés", "Vidage des corbeilles"],
        "etapes": [
            ("Visite ou échange", "Nous définissons ensemble les surfaces, les tâches et la fréquence."),
            ("Devis", "Un devis détaillé, passage par passage."),
            ("Interventions", "Au rythme convenu, au moment qui vous arrange."),
            ("Suivi", "Un interlocuteur unique pour ajuster les tâches au fil du temps."),
        ],
        "faq": [
            ("Quelle fréquence pour l'entretien de bureaux ?",
             "Cela dépend du nombre de personnes et de l'usage des locaux : chaque jour, plusieurs fois par semaine ou chaque semaine. Nous ajustons avec vous."),
            ("Fournissez-vous les produits ?",
             "Oui, nous venons avec notre matériel et nos produits. Les consommables (papier, savon) peuvent être fournis sur demande."),
            ("Les entreprises ont-elles droit au crédit d'impôt ?",
             "Non. Le crédit d'impôt et l'avance immédiate sont réservés aux particuliers. Les professionnels reçoivent une facture."),
        ],
        "cta_titre": "Un devis pour l'entretien de vos locaux ?",
        "cta_texte": "Indiquez la surface, le type de locaux et la fréquence souhaitée : vous recevez rapidement un devis gratuit et sans engagement.",
    },
    {
        "path": "/nettoyage-de-fin-de-chantier",
        "nav": "Nettoyage de fin de chantier",
        "title": "Nettoyage de fin de chantier en Île-de-France | Balayo",
        "description": "Nettoyage de fin de chantier en Île-de-France : poussière de travaux, traces de peinture et de plâtre, sols et menuiseries. Artisans, promoteurs et particuliers. Devis gratuit.",
        "eyebrow": "Après travaux · livraison",
        "h1": "Nettoyage de fin de chantier",
        "lead": "Poussière fine partout, traces de peinture, de plâtre et de colle : nous livrons un logement ou un local propre et prêt à l'emploi après les travaux.",
        "reassurance": [("sparkle", "Prêt à livrer"), ("users", "Artisans, promoteurs, particuliers")],
        "pro": True, "ai": False,
        "intro_titre": "Un chantier laisse toujours des traces",
        "intro": [
            "Une fois les travaux terminés, une poussière très fine s'est déposée sur toutes les surfaces, jusque dans les placards et les rails. Sols, sanitaires et menuiseries portent encore des traces de peinture, de plâtre ou de colle.",
            "Nous dépoussiérons d'abord, puis retirons les résidus avec des outils adaptés, avant le nettoyage complet des sols, des sanitaires et des menuiseries.",
        ],
        "liste_titre": "Ce que nous retirons",
        "liste": ["Poussière de travaux sur toutes les surfaces", "Traces de peinture et de plâtre", "Colle et étiquettes", "Résidus dans les rails et les placards", "Sols encrassés", "Sanitaires et cuisine neufs à nettoyer"],
        "etapes": [
            ("Évaluation", "Visite ou description du chantier pour établir le devis et la date."),
            ("Dépoussiérage", "Aspiration de la poussière fine sur toutes les surfaces, du haut vers le bas."),
            ("Résidus", "Retrait des traces de peinture, de plâtre et de colle, sans abîmer les matériaux."),
            ("Finitions", "Sols, sanitaires et menuiseries nettoyés, contrôle avant la livraison."),
        ],
        "faq": [
            ("Intervenez-vous pour les entreprises du bâtiment ?",
             "Oui : artisans, entreprises générales et promoteurs, avant la réception des travaux ou la remise des clés."),
            ("Et pour les particuliers après une rénovation ?",
             "Oui, après une rénovation ou des travaux dans votre logement. Le devis est établi selon la surface et l'état du chantier."),
            ("Nettoyez-vous les vitres en fin de chantier ?",
             f"Les vitres intérieures accessibles, oui. Pour de grandes surfaces vitrées, notre site dédié Balayo Vitres prend le relais."),
        ],
        "cta_titre": "Un chantier à livrer ?",
        "cta_texte": "Indiquez la surface, le type de travaux et la date de livraison : vous recevez rapidement un devis gratuit et sans engagement.",
    },
]

# Pages en attente (non publiées) : à revoir avant de les remettre dans SITUATIONS.
BROUILLONS = [
    {
        "path": "/debarras",
        "nav": "Débarras",
        "title": "Débarras en Île-de-France : maison, cave, succession | Balayo",
        "description": "Débarras de maison, appartement, cave, grenier, garage ou bureaux en Île-de-France : tri, évacuation des encombrants et nettoyage des lieux vidés. Devis gratuit.",
        "eyebrow": "Débarras · particuliers et professionnels",
        "h1": "Débarras en Île-de-France",
        "lead": "Maison, appartement, cave, grenier, garage, succession ou bureaux : nous trions, évacuons et laissons les lieux propres. Un seul interlocuteur, du débarras au nettoyage.",
        "reassurance": [("box", "Tous types de débarras"), ("sparkle", "Nettoyage après débarras")],
        "pro": False, "ai": False,
        "rappel": True,
        "intro_titre": "Vider et nettoyer, en une seule fois",
        "intro": [
            "Un logement à vider après un décès, une cave ou un grenier qui déborde, des meubles à évacuer avant un déménagement, des bureaux à libérer : nous prenons en charge le débarras de A à Z.",
            "L'avantage d'une entreprise de nettoyage : une fois les lieux vidés, nous les nettoyons aussitôt. Vous récupérez un espace prêt à être rendu, vendu, loué ou réaménagé.",
        ],
        "liste_titre": "Ce que nous débarrassons",
        "liste": ["Maisons et appartements", "Caves, greniers et garages", "Successions et logements après décès", "Encombrants et meubles", "Bureaux et locaux professionnels", "Logements très encombrés (Diogène)"],
        "etapes": [
            ("Devis gratuit", "Nous échangeons sur les lieux, le volume et ce qui doit être gardé, puis établissons un devis."),
            ("Tri", "Les objets à conserver sont mis de côté avec vous avant toute évacuation."),
            ("Évacuation", "Meubles, encombrants et déchets sont évacués en filière adaptée."),
            ("Nettoyage", "Les lieux vidés sont nettoyés : sols, surfaces, cuisine et sanitaires."),
        ],
        "faq": [
            ("Quels types de débarras faites-vous ?",
             "Tous : maison, appartement, cave, grenier, garage, succession, encombrants, bureaux et locaux professionnels, ainsi que les logements très encombrés."),
            ("Les objets sont-ils tous jetés ?",
             "Non. Ce que vous souhaitez garder est trié avec vous avant l'évacuation."),
            ("Pouvez-vous nettoyer après le débarras ?",
             "Oui, c'est notre métier : les lieux vidés sont nettoyés dans la foulée, pour un logement ou un local prêt à être rendu, vendu ou loué."),
            ("Comment est établi le prix ?",
             "Selon le volume à évacuer, l'accès (étage, ascenseur, cave) et le nettoyage souhaité. Le devis est gratuit et sans engagement."),
            ("Intervenez-vous pour les professionnels ?",
             "Oui : bureaux, commerces, locaux et archives, à la demande d'une entreprise, d'un bailleur ou d'un syndic."),
        ],
        "cta_titre": "Des lieux à débarrasser ?",
        "cta_texte": "Laissez votre nom et votre numéro : nous vous rappelons pour un devis gratuit, sans engagement.",
    },
]

URLS = [s["path"] for s in SITUATIONS]


def _liens(pro, sauf):
    groupe = [s for s in SITUATIONS if s["pro"] == pro and s["path"] != sauf]
    return " · ".join(f'<a href="{s["path"]}" class="text-link">{s["nav"]}</a>' for s in groupe)


def situation_page(s):
    path = s["path"]
    parent = ("Professionnels", P_PRO) if s["pro"] else ("Particuliers", P_PART)
    crumbs = [("Accueil", "/"), parent, (s["nav"], path)]
    glass = {"glass": GLASS_PRO} if (s["pro"] or not s["ai"]) else {}
    if s["ai"]:
        reassurance = OFFRE + [("check", "Devis gratuit")]
    else:
        reassurance = s["reassurance"] + [OFFRE[0]]
    autres = _liens(s["pro"], path)
    body = f"""{breadcrumb_html(crumbs)}
{hero(s['eyebrow'], s['h1'], s['lead'], reassurance[:3], path=path, rappel=s.get('rappel', False), **glass)}
{s.get('bloc', '')}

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

{ai_box("Particuliers : vous ne payez que la moitié", COURT, etapes=False, alt=False, prix=s.get("prix", True), note=s.get("note_ai", "Pour les particuliers : ménage et remise en état à domicile")) if s['ai'] else ''}

{steps_block(s['etapes'], eyebrow="Notre méthode", title="Comment nous procédons")}

  <section>
    <div class="container">
      <div class="cross-link-box" style="margin-top:0;">
        <p><strong>Autres prestations :</strong> {autres}. Nous intervenons dans toute l'Île-de-France : consultez nos <a href="{P_ZONES}" class="text-link">zones d'intervention</a>.</p>
      </div>
    </div>
  </section>

{faq_block(s['faq'], title="Questions fréquentes")}

{cta_final(s['cta_titre'], s['cta_texte'])}
"""
    schemas = [business_schema(), service_schema(s["h1"], "Île-de-France"), breadcrumb_schema(crumbs), faq_schema(s["faq"])]
    write(path, page(path, s["title"], s["description"], body, schemas))


def all_situations():
    for s in SITUATIONS:
        situation_page(s)
