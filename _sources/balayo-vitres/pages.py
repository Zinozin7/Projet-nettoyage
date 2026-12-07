"""Pages générales : accueil, particuliers, professionnels, zones, contact,
pages légales, 404, sitemap et robots.txt."""
import os

from layout import (
    SITE, PHONE, PHONE_TEL, EMAIL, LASTMOD, icon, check_list, section_head, faq_block, faq_schema,
    cta_final, steps_block, breadcrumb_html, breadcrumb_schema, business_schema, service_schema, page,
)
from build import write, hero, paragraphs, audience_block, OUT
import content_departements
import content_villes

DEPTS = content_departements.DEPARTEMENTS
VILLES = content_villes.VILLES

METHODE = [
    ("Échange et devis", "Vous nous décrivez vos vitres (nombre, type, accès). Nous établissons un devis gratuit, après visite si nécessaire."),
    ("Préparation", "Protection des sols et des rebords, dépoussiérage des cadres, des rails et des encadrements avant de toucher au verre."),
    ("Nettoyage", "Mouilleur, raclette et microfibre, avec des produits adaptés au verre et aux menuiseries, à l'intérieur comme à l'extérieur accessible."),
    ("Contrôle", "Vérification à contre-jour de chaque vitre, reprise des bords et essuyage des cadres et des appuis avant notre départ."),
]


def ucfirst(t):
    return t[:1].upper() + t[1:]


def cards(items, link=None):
    out = []
    for ic, t, txt in items:
        more = f'\n          <a href="{link[0]}" class="card-link">{link[1]} {icon("arrow")}</a>' if link else ""
        out.append(f"""        <article class="service-card">
          <span class="icon-wrap">{icon(ic)}</span>
          <h3>{t}</h3>
          <p>{txt}</p>{more}
        </article>""")
    return "\n".join(out)


def reasons(items):
    return "\n".join(f"""        <div class="reason-card">
          <span class="icon-wrap">{icon(ic)}</span>
          <h3>{t}</h3>
          <p>{txt}</p>
        </div>""" for ic, t, txt in items)


def includes(items):
    return "\n".join(f'        <div class="include-item">{icon("check")}{t}</div>' for t in items)


def dept_chips():
    return "\n".join(f'          <a href="/nettoyage-vitres-{d["slug"]}">{d["nom"]}</a>' for d in DEPTS)


def trust_bar(items):
    cells = "\n".join(f"""      <div class="trust-item">
        <span class="icon-wrap">{icon(ic)}</span>
        <div><strong>{t}</strong><span>{s}</span></div>
      </div>""" for ic, t, s in items)
    return f"""  <section class="trust-bar section-tint">
    <div class="container trust-grid">
{cells}
    </div>
  </section>"""


# ------------------------------------------------------------------ accueil
def accueil():
    faq = [
        ("Dans quels départements intervenez-vous ?",
         "Dans les huit départements d'Île-de-France : Paris, Seine-et-Marne, Yvelines, Essonne, Hauts-de-Seine, Seine-Saint-Denis, Val-de-Marne et Val-d'Oise. Notre siège est à Lagny-sur-Marne, en Seine-et-Marne."),
        ("Nettoyez-vous l'intérieur et l'extérieur des vitres ?",
         "Oui. Nous nettoyons les deux faces de chaque vitre accessible, ainsi que les cadres, les rebords et les rails des baies coulissantes."),
        ("Comment obtenez-vous des vitres sans traces ?",
         "Par la méthode : dépoussiérage des cadres d'abord, puis mouilleur, raclette et microfibre propre, et enfin un contrôle de chaque vitre à contre-jour, bords compris. Les produits sont adaptés au verre et aux menuiseries."),
        ("Comment obtenir un devis ?",
         "Appelez-nous ou remplissez le formulaire de contact en indiquant votre commune, le nombre et le type de vitres et leur accès. Le devis est gratuit et sans engagement."),
        ("Intervenez-vous sur les vitres en hauteur ?",
         "Oui, selon la configuration. Les vitres accessibles depuis le sol, l'intérieur, un balcon ou un escabeau sont traitées couramment. Pour les vitres en hauteur, les accès difficiles ou les vitrages complexes, nous étudions chaque situation au cas par cas lors du devis."),
        ("Proposez-vous des passages réguliers ?",
         "Oui, pour les particuliers (deux à quatre fois par an, par exemple) comme pour les professionnels (chaque semaine, chaque mois ou chaque trimestre). Le rythme est fixé ensemble lors du devis."),
    ]
    services = [
        ("window", "Fenêtres et portes-fenêtres", "Fenêtres à battants, oscillo-battantes ou à petits carreaux, intérieur et extérieur, avec les cadres et les appuis."),
        ("bay", "Baies vitrées", "Grandes baies coulissantes et galandages, rails compris, pour retrouver toute la lumière de votre pièce de vie."),
        ("veranda", "Vérandas", "Parois vitrées, montants et rails des vérandas et jardins d'hiver ; toiture étudiée lors du devis."),
        ("roof", "Fenêtres de toit", "Velux et fenêtres de toit qui basculent, nettoyés depuis l'intérieur sans monter sur la toiture."),
        ("shop", "Vitrines de commerces", "Vitrines et portes d'entrée nettoyées avant l'ouverture, en passage ponctuel ou régulier."),
        ("office", "Bureaux et halls", "Halls d'accueil, cloisons vitrées et fenêtres de bureaux, en dehors des heures de présence."),
    ]
    pourquoi = [
        ("window", "Un spécialiste des vitres", "Le nettoyage de vitres est notre métier sur ce site : matériel, méthode et organisation sont pensés pour le verre."),
        ("pin", "Toute l'Île-de-France", "Basés à Lagny-sur-Marne, nous intervenons dans les huit départements franciliens."),
        ("tag", "Devis gratuit", "Chaque intervention commence par un devis gratuit et sans engagement, adapté à vos vitres réelles."),
        ("users", "Particuliers et professionnels", "Une maison, un appartement, une vitrine ou un plateau de bureaux : l'organisation s'adapte."),
        ("calendar", "Passages réguliers", "Un seul passage ou un rythme fixé à l'avance, avec facture pour les professionnels."),
        ("shield", "Chaque configuration étudiée", "Hauteur, accès, vitrages particuliers : chaque situation est examinée lors du devis, pour intervenir en sécurité."),
    ]
    body = f"""{hero("Spécialiste du nettoyage de vitres en Île-de-France", "Nettoyage de vitres en Île-de-France",
        "Fenêtres, baies vitrées, vérandas, vitrines et bureaux : Balayo Vitres intervient chez les particuliers et les professionnels dans toute l'Île-de-France, depuis son siège de Lagny-sur-Marne. Demandez votre devis gratuit.",
        [("check", "Devis gratuit"), ("pin", "Les 8 départements"), ("users", "Particuliers &amp; professionnels")],
        alt="Nettoyage de vitres à la raclette sur une façade par Balayo Vitres", path="/")}

{trust_bar([("tag", "Devis gratuit", "Sans engagement"), ("pin", "Siège à Lagny-sur-Marne", "Seine-et-Marne"), ("window", "Île-de-France", "Les 8 départements"), ("users", "Particuliers &amp; pros", "Maisons, commerces, bureaux")])}

{audience_block("Un nettoyage de vitres pour chaque situation",
    "Maison, appartement ou résidence : nous laissons des vitres sans traces, à l'intérieur et à l'extérieur, avec les cadres, les rebords et les rails.",
    ["Fenêtres, baies vitrées et vérandas", "Fenêtres de toit accessibles", "Passage unique ou plusieurs fois par an"],
    "Commerces, bureaux, cabinets, hôtels et copropriétés : passage ponctuel ou entretien régulier, à l'heure qui convient à votre activité.",
    ["Vitrines et portes d'entrée", "Halls, bureaux et cloisons vitrées", "Fréquence fixée ensemble sur devis"])}

  <section class="section-tint">
    <div class="container">
      {section_head("Nos prestations", "Toutes vos surfaces vitrées", "Du petit carreau à la grande baie, chaque vitrage a sa méthode.")}
      <div class="services-grid">
{cards(services)}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Pourquoi Balayo Vitres", "Un laveur de vitres professionnel, dédié au verre")}
      <div class="reasons-grid">
{reasons(pourquoi)}
      </div>
    </div>
  </section>

{steps_block(METHODE, title="Comment se déroule le nettoyage de vos vitres", tint=True)}

  <section>
    <div class="container">
      <div class="zone-box">
        <h2>Nettoyage de vitres dans toute l'Île-de-France</h2>
        <p>Notre siège est à Lagny-sur-Marne, en Seine-et-Marne. De là, nous intervenons dans les huit départements franciliens, chez les particuliers comme chez les professionnels. Vous cherchez un laveur de vitres près de chez vous ? Choisissez votre département pour voir les bâtiments, les contraintes et les communes que nous connaissons sur place.</p>
        <div class="city-tags">
{dept_chips()}
        </div>
        <p style="margin-top:22px;"><a href="/zones-d-intervention" class="btn btn-light">Toutes nos zones d'intervention</a></p>
      </div>
    </div>
  </section>

{faq_block(faq, title="Questions fréquentes sur le nettoyage de vitres")}

{cta_final("Besoin d'un nettoyage de vitres en Île-de-France ?")}
"""
    schemas = [business_schema([d["nom"] for d in DEPTS]), service_schema("Nettoyage de vitres en Île-de-France", "Île-de-France"), faq_schema(faq)]
    write("/", page("/", "Nettoyage de vitres en Île-de-France | Balayo Vitres",
                    "Nettoyage de vitres en Île-de-France pour particuliers et professionnels : fenêtres, baies vitrées, vérandas, vitrines, bureaux. Devis gratuit.",
                    body, schemas))


# ------------------------------------------------------------------ particuliers
def particuliers():
    path = "/nettoyage-vitres-particuliers"
    crumbs = [("Accueil", "/"), ("Particuliers", path)]
    faq = [
        ("À quelle fréquence faire nettoyer ses vitres ?",
         "Pour une maison ou un appartement, deux à quatre passages par an suffisent en général : au printemps, après le pollen, et à l'automne, après la chute des feuilles. Près d'une route passante, d'un bois ou d'une rivière, un passage de plus peut être utile."),
        ("Dois-je être présent pendant l'intervention ?",
         "Il faut que nous puissions accéder à l'intérieur pour nettoyer les deux faces des vitres. Vous pouvez être présent ou confier les clés à une personne de confiance, comme vous le souhaitez."),
        ("Nettoyez-vous les rails et les cadres ?",
         "Oui. Les cadres, les rebords et les rails des baies coulissantes sont compris dans le nettoyage : c'est souvent là que s'accumulent terre, feuilles et poussière."),
        ("Que faire s'il pleut le jour prévu ?",
         "Une pluie légère n'empêche pas l'intervention, surtout côté intérieur. En cas de forte pluie ou de vent, nous vous proposons de décaler le passage à une date proche."),
        ("Intervenez-vous avant un déménagement ou un état des lieux ?",
         "Oui. Indiquez-nous la date de remise des clés : nous plaçons le passage quelques jours avant, pour que les vitres soient nettes le jour de l'état des lieux."),
    ]
    occasions = [
        ("calendar", "Au printemps", "Après l'hiver et la saison du pollen, pour retrouver toute la lumière dans la maison."),
        ("leaf", "À l'automne", "Après la chute des feuilles, avant les journées courtes où chaque rayon de soleil compte."),
        ("home", "Avant une vente ou une location", "Des vitres nettes rendent les pièces plus lumineuses lors des visites et sur les photos."),
        ("file", "Avant un état des lieux", "À l'entrée comme à la sortie d'un logement, un point souvent contrôlé."),
    ]
    body = f"""{breadcrumb_html(crumbs)}
{hero("Particuliers · maisons et appartements", "Nettoyage de vitres pour les particuliers",
        "Fenêtres, baies vitrées, vérandas et fenêtres de toit : nous nettoyons vos vitres à l'intérieur et à l'extérieur, avec les cadres et les rails, partout en Île-de-France. Devis gratuit.",
        [("check", "Devis gratuit"), ("home", "Intérieur et extérieur"), ("pin", "Toute l'Île-de-France")],
        alt="Nettoyage de vitres de fenêtres chez un particulier par Balayo Vitres", path="/nettoyage-vitres-particuliers")}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">Pourquoi faire appel à nous</span>
        <h2>Des vitres sans traces, sans y passer votre week-end</h2>
        <p>Nettoyer soi-même de grandes baies, une véranda ou des fenêtres à petits carreaux prend du temps, et le résultat déçoit souvent : traînées à contre-jour, coins oubliés, rails toujours encrassés. Sans le bon matériel, les vitres d'étage sont en plus difficiles à atteindre côté extérieur.</p>
        <p>Nous venons avec un matériel professionnel (mouilleur, raclette, perche, microfibre) et une méthode éprouvée. Vous retrouvez des vitres nettes et des pièces plus lumineuses, sans monter sur une chaise.</p>
      </div>
      <div>
        {check_list(["Traînées et auréoles après un nettoyage maison", "Pollen, poussière et traces de pluie", "Rails de baies coulissantes encrassés", "Fenêtres d'étage difficiles à atteindre", "Vérandas ternies par les saisons", "Manque de temps"], kind="alert", extra_class="issue-list")}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Ce que nous nettoyons", "Les vitres de votre maison ou appartement")}
      <div class="includes-grid">
{includes(["Fenêtres", "Portes-fenêtres", "Baies vitrées", "Vérandas", "Fenêtres de toit", "Vitres de balcon", "Cadres et rebords", "Rails coulissants"])}
      </div>
    </div>
  </section>

{steps_block(METHODE, title="Comment se déroule le nettoyage de vos vitres", tint=True)}

  <section>
    <div class="container">
      {section_head("Le bon moment", "Quand prévoir un lavage de vitres ?")}
      <div class="reasons-grid">
{reasons(occasions)}
      </div>
      <div class="cross-link-box">
        <p><strong>Vous êtes un professionnel ?</strong> Vitrines, bureaux, halls de copropriété : découvrez notre <a href="/nettoyage-vitres-professionnels" class="text-link">nettoyage de vitres pour les professionnels</a>. Pour savoir si nous intervenons près de chez vous, consultez nos <a href="/zones-d-intervention" class="text-link">zones d'intervention</a>.</p>
      </div>
    </div>
  </section>

{faq_block(faq, title="Questions fréquentes des particuliers")}

{cta_final("Un devis pour le nettoyage des vitres de votre logement ?", "Indiquez votre commune, le type de logement et le nombre de fenêtres, baies et vérandas : nous vous répondons avec un devis gratuit et sans engagement.")}
"""
    schemas = [business_schema(), service_schema("Nettoyage de vitres pour particuliers", "Île-de-France"), breadcrumb_schema(crumbs), faq_schema(faq)]
    write(path, page(path, "Fenêtres, baies vitrées et vérandas : nettoyage pour particuliers | Balayo Vitres",
                     "Nettoyage de vitres pour particuliers en Île-de-France : fenêtres, baies vitrées, vérandas, intérieur et extérieur, cadres et rails compris. Devis gratuit.",
                     body, schemas))


# ------------------------------------------------------------------ professionnels
def professionnels():
    path = "/nettoyage-vitres-professionnels"
    crumbs = [("Accueil", "/"), ("Professionnels", path)]
    faq = [
        ("Proposez-vous des contrats d'entretien réguliers ?",
         "Oui. Nous définissons ensemble les surfaces à traiter et la fréquence (chaque semaine, tous les quinze jours, chaque mois ou chaque trimestre). Le devis détaille le contenu de chaque passage."),
        ("Pouvez-vous intervenir en dehors de nos heures d'ouverture ?",
         "Oui : tôt le matin avant l'ouverture, en fin de journée ou le week-end selon vos contraintes et le règlement de votre immeuble."),
        ("Recevons-nous une facture ?",
         "Oui. Une facture est établie pour chaque intervention ponctuelle, ou pour chaque période dans le cadre d'un contrat régulier."),
        ("Intervenez-vous sur les façades vitrées en hauteur ?",
         "Les vitrages accessibles depuis le sol, l'intérieur, les terrasses et les balcons sont traités en entretien courant. Pour les façades en hauteur et les vitrages complexes, la configuration est étudiée au cas par cas lors du devis."),
        ("Travaillez-vous pour les syndics de copropriété ?",
         "Oui, pour les portes vitrées, sas d'entrée et parties communes. Le passage est programmé aux heures creuses, avec un affichage possible pour prévenir les résidents."),
    ]
    clients = [
        ("shop", "Commerces et boutiques", "Vitrines et portes d'entrée nettes avant l'ouverture, pour donner envie d'entrer."),
        ("drop", "Restaurants et cafés", "Vitrines, portes et vérandas de terrasse, salies par les passages et les éclaboussures."),
        ("office", "Bureaux et sièges", "Halls d'accueil, cloisons vitrées, salles de réunion et fenêtres de bureaux."),
        ("file", "Cabinets et agences", "Cabinets médicaux, agences immobilières, banques, assurances : la vitrine est votre carte de visite."),
        ("building", "Copropriétés", "Portes vitrées, sas et parties communes, à la demande du syndic ou du conseil syndical."),
        ("star", "Hôtels et résidences", "Halls, portes d'entrée et vitrages accessibles, entretenus tôt le matin."),
    ]
    formules = [
        ("sparkle", "Intervention ponctuelle", "Avant une ouverture, un évènement, une visite ou après des travaux : un passage unique, sur devis."),
        ("calendar", "Entretien régulier", "Un rythme fixé ensemble (hebdomadaire, mensuel, trimestriel), un créneau stable et une facture par période."),
        ("clock", "Horaires adaptés", "Tôt le matin, en soirée ou le week-end, pour ne pas gêner vos clients ni vos équipes."),
        ("users", "Un interlocuteur unique", "Un seul contact pour le devis, le planning et le suivi des passages."),
    ]
    etapes = [
        ("Visite et devis", "Nous faisons le point sur les surfaces vitrées, les accès et vos horaires, puis nous établissons un devis gratuit."),
        ("Planning", "Nous fixons ensemble la fréquence et les créneaux de passage, ainsi que les modalités d'accès (clés, badges, gardien)."),
        ("Intervention", "Nettoyage des vitrages intérieurs et extérieurs accessibles, des cadres et des portes, sans perturber votre activité."),
        ("Suivi", "Contrôle après chaque passage et ajustement de la fréquence si besoin, selon la saison et l'exposition."),
    ]
    body = f"""{breadcrumb_html(crumbs)}
{hero("Professionnels · commerces, bureaux, copropriétés", "Nettoyage de vitres pour les professionnels",
        "Vitrines, halls d'accueil, bureaux et parties communes : nous entretenons les vitres des entreprises d'Île-de-France, en passage ponctuel ou en contrat régulier, à l'heure qui convient à votre activité. Devis gratuit.",
        [("check", "Devis gratuit"), ("clock", "Hors heures d'ouverture"), ("file", "Facture fournie")],
        alt="Nettoyage de vitres de vitrine et de bureaux par Balayo Vitres", path="/nettoyage-vitres-professionnels")}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">Votre image</span>
        <h2>Des vitres nettes, la première impression de vos clients</h2>
        <p>Avant même d'entrer, vos clients voient votre vitrine ou votre hall d'accueil. Des vitres ternes, marquées de traces de doigts ou de pollution donnent une impression de négligence ; des vitres claires mettent en valeur vos produits et votre accueil.</p>
        <p>Nous organisons l'entretien de vos vitres pour qu'il se fasse sans y penser : un créneau fixe, un passage rapide et une facture claire. Vous gardez des vitrages nets toute l'année, sans mobiliser vos équipes.</p>
      </div>
      <div>
        {check_list(["Vitrines exposées à la pollution et aux passants", "Traces de doigts sur les portes d'entrée", "Halls et sas très fréquentés", "Cloisons vitrées marquées dans les bureaux", "Pas de temps à y consacrer en interne"], kind="alert", extra_class="issue-list")}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Nos clients professionnels", "Un laveur de vitres pour les commerces, bureaux et copropriétés")}
      <div class="services-grid">
{cards(clients)}
      </div>
    </div>
  </section>

  <section class="section-tint">
    <div class="container">
      {section_head("Nos formules", "Un lavage de vitres organisé autour de votre activité")}
      <div class="reasons-grid">
{reasons(formules)}
      </div>
    </div>
  </section>

{steps_block(etapes, eyebrow="Notre organisation", title="Comment nous mettons en place l'entretien de vos vitres")}

  <section>
    <div class="container">
      <div class="cross-link-box" style="margin-top:0;">
        <p><strong>Où intervenons-nous ?</strong> Dans toute l'Île-de-France, avec une forte présence dans les pôles tertiaires : <a href="/nettoyage-vitres-paris" class="text-link">Paris</a>, <a href="/nettoyage-vitres-hauts-de-seine" class="text-link">Hauts-de-Seine</a>, <a href="/nettoyage-vitres-seine-saint-denis" class="text-link">Seine-Saint-Denis</a> et <a href="/nettoyage-vitres-marne-la-vallee" class="text-link">Marne-la-Vallée</a>. Voir toutes nos <a href="/zones-d-intervention" class="text-link">zones d'intervention</a>. Vous êtes un particulier ? Consultez notre <a href="/nettoyage-vitres-particuliers" class="text-link">nettoyage de vitres pour les particuliers</a>.</p>
      </div>
    </div>
  </section>

{faq_block(faq, title="Questions fréquentes des professionnels")}

{cta_final("Un devis pour l'entretien des vitres de vos locaux ?", "Décrivez vos locaux, les surfaces vitrées et la fréquence souhaitée : nous vous répondons avec un devis gratuit et sans engagement.")}
"""
    schemas = [business_schema(), service_schema("Nettoyage de vitres pour professionnels", "Île-de-France"), breadcrumb_schema(crumbs), faq_schema(faq)]
    write(path, page(path, "Vitrines, bureaux et copropriétés : nettoyage de vitres pro | Balayo Vitres",
                     "Nettoyage de vitres pour professionnels en Île-de-France : vitrines, bureaux, halls, copropriétés. Passage ponctuel ou contrat régulier. Devis gratuit.",
                     body, schemas))


# ------------------------------------------------------------------ zones
def zones():
    path = "/zones-d-intervention"
    crumbs = [("Accueil", "/"), ("Zones d'intervention", path)]
    dcards = "\n".join(f"""        <a class="city-card" href="/nettoyage-vitres-{d['slug']}">
          <span class="dept">{d['h1'].split('(')[-1].rstrip(')')}</span>
          <h3>{d['nom']}</h3>
          <p>{ucfirst(d['eyebrow'].split('·', 1)[-1].strip())}</p>
        </a>""" for d in DEPTS)
    vcards = "\n".join(f"""        <a class="city-card" href="/nettoyage-vitres-{v['slug']}">
          <span class="dept">{v['dept_nom']}</span>
          <h3>{v['nom']}</h3>
          <p>{ucfirst(v['description'].split(':', 1)[-1].split('.')[0].strip())}.</p>
        </a>""" for v in VILLES)
    body = f"""{breadcrumb_html(crumbs)}
  <section class="hero" style="padding-bottom:60px;">
    <div class="container hero-grid hero-grid-solo">
      <div class="hero-text">
        <span class="eyebrow">Zones d'intervention</span>
        <h1>Nos zones d'intervention <b>en Île-de-France</b></h1>
        <p class="lead">Depuis notre siège de Lagny-sur-Marne, nous assurons le nettoyage de vitres dans les huit départements d'Île-de-France. Choisissez votre département ou votre ville pour découvrir les bâtiments et les situations que nous rencontrons sur place.</p>
        <div class="cta-row">
          <a href="/contact" class="btn btn-primary">Demander un devis gratuit</a>
          <a href="tel:{PHONE_TEL}" class="btn btn-outline">Appeler le {PHONE}</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section-tint" style="padding-top:60px;">
    <div class="container">
      {section_head("Départements", "Les 8 départements d'Île-de-France", "Chaque page présente les bâtiments types, les contraintes d'accès et les communes desservies.")}
      <div class="city-grid cols-4">
{dcards}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Villes", "Nos pages villes", "Des pages détaillées pour les communes où nous intervenons le plus souvent.")}
      <div class="city-grid cols-4">
{vcards}
      </div>
      <div class="cross-link-box">
        <p><strong>Votre commune n'a pas encore de page ?</strong> Nous intervenons dans toute l'Île-de-France : indiquez simplement votre adresse dans votre <a href="/contact" class="text-link">demande de devis</a>.</p>
      </div>
    </div>
  </section>

{cta_final("Un devis pour le nettoyage de vos vitres ?")}
"""
    schemas = [business_schema([d["nom"] for d in DEPTS]), breadcrumb_schema(crumbs)]
    write(path, page(path, "Zones d'intervention en Île-de-France : 8 départements | Balayo Vitres",
                     "Nettoyage de vitres à Paris, en Seine-et-Marne, Yvelines, Essonne, Hauts-de-Seine, Seine-Saint-Denis, Val-de-Marne et Val-d'Oise. Devis gratuit.",
                     body, schemas))


# ------------------------------------------------------------------ contact
def contact():
    path = "/contact"
    crumbs = [("Accueil", "/"), ("Contact", path)]
    dept_opts = "\n".join(f'              <option value="{d["nom"]}">{d["nom"]}</option>' for d in DEPTS)
    body = f"""{breadcrumb_html(crumbs)}
  <section class="hero" style="padding-bottom:60px;">
    <div class="container hero-grid hero-grid-solo">
      <div class="hero-text">
        <span class="eyebrow">Contact</span>
        <h1>Demandez votre <b>devis gratuit</b></h1>
        <p class="lead">Décrivez vos vitres et votre adresse : nous revenons vers vous rapidement avec un devis gratuit et sans engagement. Vous pouvez aussi nous appeler directement.</p>
      </div>
    </div>
  </section>

  <section class="section-tint" style="padding-top:40px;">
    <div class="container split" style="align-items:flex-start;">
      <div>
        <h2>Nos coordonnées</h2>
        <ul class="check-list" style="margin-top:24px;">
          <li>{icon("phone")}<a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a></li>
          <li>{icon("file")}<a href="mailto:{EMAIL}" class="text-link">{EMAIL}</a></li>
          <li>{icon("pin")}<span>Siège : 28 avenue de la Victoire, 77400 Lagny-sur-Marne</span></li>
          <li>{icon("window")}<span>Intervention dans toute l'Île-de-France</span></li>
        </ul>
        <div style="margin-top:36px;">
          <h3>Pour un devis précis, indiquez-nous</h3>
          {check_list(["Votre commune et le type de bâtiment", "Le nombre de fenêtres, baies, vérandas ou vitrines", "L'étage et l'accès (balcon, jardin, hauteur, vitrages particuliers)", "Pour les professionnels : la fréquence souhaitée"])}
        </div>
        <div style="margin-top:36px;">
          <h3>Avant de nous écrire</h3>
          <p>Retrouvez le détail de nos prestations de <a href="/nettoyage-vitres-particuliers" class="text-link">nettoyage de vitres pour les particuliers</a> (fenêtres, baies vitrées, vérandas) et de <a href="/nettoyage-vitres-professionnels" class="text-link">nettoyage de vitres pour les professionnels</a> (vitrines, bureaux, copropriétés). Vérifiez aussi que votre commune fait partie de nos <a href="/zones-d-intervention" class="text-link">zones d'intervention en Île-de-France</a>.</p>
        </div>
      </div>

      <div>
        <div class="form-success" id="form-success">Merci, votre demande a bien été envoyée. Nous revenons vers vous très rapidement.</div>
        <form class="contact-form" action="https://formsubmit.co/{EMAIL}" method="POST">
          <input type="hidden" name="_subject" value="Nouvelle demande de devis - Balayo Vitres">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_next" value="{SITE}/contact?envoye=1">
          <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
          <div class="form-row">
            <label for="cf-name">Nom</label>
            <input type="text" id="cf-name" name="nom" autocomplete="name" required>
          </div>
          <div class="form-row">
            <label for="cf-phone">Téléphone</label>
            <input type="tel" id="cf-phone" name="telephone" autocomplete="tel" required>
          </div>
          <div class="form-row">
            <label for="cf-email">E-mail (facultatif)</label>
            <input type="email" id="cf-email" name="email" autocomplete="email">
          </div>
          <div class="form-row">
            <label for="cf-type">Vous êtes</label>
            <select id="cf-type" name="client">
              <option value="Particulier">Un particulier</option>
              <option value="Professionnel">Un professionnel</option>
              <option value="Syndic / copropriété">Un syndic ou une copropriété</option>
            </select>
          </div>
          <div class="form-row">
            <label for="cf-dept">Département</label>
            <select id="cf-dept" name="departement">
{dept_opts}
            </select>
          </div>
          <div class="form-row">
            <label for="cf-city">Commune</label>
            <input type="text" id="cf-city" name="commune" autocomplete="address-level2" required>
          </div>
          <div class="form-row">
            <label for="cf-vitres">Vitres concernées</label>
            <select id="cf-vitres" name="vitres">
              <option>Fenêtres et portes-fenêtres</option>
              <option>Baies vitrées</option>
              <option>Véranda</option>
              <option>Vitrine de commerce</option>
              <option>Bureaux ou hall d'accueil</option>
              <option>Parties communes</option>
              <option>Plusieurs types</option>
            </select>
          </div>
          <div class="form-row">
            <label for="cf-message">Votre message</label>
            <textarea id="cf-message" name="message" rows="4" placeholder="Nombre de vitres, étage, accès, fréquence souhaitée..."></textarea>
          </div>
          <button type="submit" class="btn btn-primary">Envoyer ma demande de devis</button>
          <p class="form-note">Vos informations servent uniquement à répondre à votre demande. Voir notre <a href="/politique-de-confidentialite" class="text-link">politique de confidentialité</a>.</p>
        </form>
      </div>
    </div>
  </section>
"""
    extra = """
<script>document.addEventListener('DOMContentLoaded',function(){if(/[?&]envoye=1/.test(location.search)){var m=document.getElementById('form-success');if(m){m.classList.add('is-visible');m.scrollIntoView({block:'center'});}}});</script>"""
    write(path, page(path, "Devis gratuit pour le nettoyage de vos vitres | Balayo Vitres",
                     "Devis gratuit pour le nettoyage de vos vitres en Île-de-France : formulaire, téléphone au 07 86 43 80 05 ou e-mail. Réponse rapide, sans engagement.",
                     body, [business_schema(), breadcrumb_schema(crumbs)], extra_head=extra))


# ------------------------------------------------------------------ pages légales
def legal(path, title, h1, content, desc=None):
    crumbs = [("Accueil", "/"), (h1, path)]
    body = f"""{breadcrumb_html(crumbs)}
  <section>
    <div class="container prose">
      <h1>{h1}</h1>
{content}
    </div>
  </section>
"""
    write(path, page(path, f"{title} | Balayo Vitres", desc or f"{title} du site balayo-vitres.fr.", body, [breadcrumb_schema(crumbs)]))


def mentions():
    legal("/mentions-legales", "Mentions légales", "Mentions légales", f"""      <h2>Éditeur du site</h2>
      <p>
        Nom commercial : Balayo (site Balayo Vitres)<br>
        Dénomination sociale : Flow Digital Resell<br>
        Forme juridique : SASU au capital social de 2 200 €<br>
        SIRET : 953 791 860 00026<br>
        Adresse du siège : 28 avenue de la Victoire, 77400 Lagny-sur-Marne<br>
        Téléphone : <a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a><br>
        E-mail : <a href="mailto:{EMAIL}" class="text-link">{EMAIL}</a>
      </p>
      <h2>Directeur de la publication</h2>
      <p>[NOM PRÉNOM À RENSEIGNER]</p>
      <h2>Hébergement du site</h2>
      <p>
        Hébergeur : [NOM DE L'HÉBERGEUR À RENSEIGNER]<br>
        Adresse : [ADRESSE À RENSEIGNER]<br>
        Contact : [CONTACT À RENSEIGNER]
      </p>
      <h2>Propriété intellectuelle</h2>
      <p>L'ensemble des contenus présents sur ce site (textes, mises en page, éléments graphiques, photographies) est la propriété de Balayo, sauf mention contraire. Toute reproduction, totale ou partielle, sans autorisation préalable est interdite.</p>
      <h2>Données personnelles</h2>
      <p>Les informations transmises via le formulaire de contact sont utilisées uniquement pour répondre à votre demande de devis ou de renseignement. Pour en savoir plus, consultez notre <a href="/politique-de-confidentialite" class="text-link">politique de confidentialité</a>.</p>
      <h2>Autre site de l'entreprise</h2>
      <p>Balayo édite également le site <a href="https://nettoyage-94.fr" class="text-link">nettoyage-94.fr</a>, consacré à ses autres prestations de nettoyage (canapés, tapis, fins de chantier).</p>""",
          "Mentions légales de balayo-vitres.fr : éditeur Balayo (Flow Digital Resell, SASU), siège à Lagny-sur-Marne, hébergement et propriété intellectuelle.")


def confidentialite():
    legal("/politique-de-confidentialite", "Politique de confidentialité", "Politique de confidentialité", f"""      <p>Cette page explique quelles données sont collectées sur le site Balayo Vitres, pour quelle raison, et comment exercer vos droits.</p>
      <h2>Responsable du traitement</h2>
      <p>Balayo (Flow Digital Resell, SASU), 28 avenue de la Victoire, 77400 Lagny-sur-Marne, est responsable du traitement des données collectées via ce site.</p>
      <h2>Données collectées</h2>
      <p>Lorsque vous utilisez notre formulaire de demande de devis, nous collectons les informations que vous saisissez : nom, numéro de téléphone, adresse e-mail (facultative), type de client, département, commune, type de vitres et contenu de votre message.</p>
      <h2>Finalité de la collecte</h2>
      <p>Ces informations sont utilisées uniquement pour répondre à votre demande de devis ou de renseignement, et pour organiser une éventuelle intervention.</p>
      <h2>Transmission du formulaire</h2>
      <p>Le formulaire est transmis par e-mail via le service FormSubmit (formsubmit.co), qui achemine votre message jusqu'à notre adresse.</p>
      <h2>Durée de conservation</h2>
      <p>Les données transmises via le formulaire sont conservées pendant le temps nécessaire au traitement de votre demande de devis puis, si une prestation est réalisée, pendant toute la durée de la relation commerciale. Elles sont ensuite archivées pendant la durée imposée par les obligations légales et comptables.</p>
      <p>Si votre demande n'aboutit pas à une prestation, vos données de prospect sont conservées au maximum 3 ans à compter de notre dernier contact, puis supprimées. Cette durée peut être ajustée sur simple demande de votre part.</p>
      <h2>Destinataires des données</h2>
      <p>Vos données sont destinées à Balayo et ne sont ni vendues ni transmises à des tiers à des fins commerciales.</p>
      <h2>Vos droits</h2>
      <p>Conformément à la réglementation en vigueur, vous disposez d'un droit d'accès, de rectification et de suppression de vos données personnelles. Pour exercer ces droits, contactez-nous au <a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a> ou à <a href="mailto:{EMAIL}" class="text-link">{EMAIL}</a>.</p>
      <h2>Cookies</h2>
      <p>Ce site utilise uniquement des cookies techniques, nécessaires à son bon fonctionnement (affichage des pages, police de caractères, envoi du formulaire). Ces cookies ne nécessitent pas votre consentement.</p>
      <p>Si des outils de mesure d'audience ou de publicité venaient à être ajoutés, ils ne seraient activés qu'après recueil de votre consentement, via un bandeau vous permettant de les accepter ou de les refuser. Cette page serait alors mise à jour.</p>""",
          "Politique de confidentialité de Balayo Vitres : données du formulaire de devis, durée de conservation, cookies et exercice de vos droits.")


def page_404():
    body = f"""  <section class="hero">
    <div class="container hero-grid hero-grid-solo">
      <div class="hero-text">
        <span class="eyebrow">Page introuvable</span>
        <h1>Cette page <b>n'existe pas</b></h1>
        <p class="lead">Le lien que vous avez suivi est peut-être ancien ou incomplet. Vous pouvez revenir à l'accueil, consulter nos zones d'intervention ou demander directement un devis.</p>
        <div class="cta-row">
          <a href="/" class="btn btn-primary">Retour à l'accueil</a>
          <a href="/zones-d-intervention" class="btn btn-outline">Zones d'intervention</a>
        </div>
      </div>
    </div>
  </section>
"""
    html = page("/404", "Page introuvable | Balayo Vitres", "Cette page n'existe pas.", body, noindex=True)
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("écrit : /404.html")


def sitemap_robots():
    urls = [("/", "1.0"), ("/nettoyage-vitres-particuliers", "0.9"), ("/nettoyage-vitres-professionnels", "0.9"), ("/zones-d-intervention", "0.8")]
    urls += [(f"/nettoyage-vitres-{d['slug']}", "0.8") for d in DEPTS]
    urls += [(f"/nettoyage-vitres-{v['slug']}", "0.7") for v in VILLES]
    urls += [("/contact", "0.6"), ("/mentions-legales", "0.2"), ("/politique-de-confidentialite", "0.2")]
    rows = "\n".join(f"""  <url>
    <loc>{SITE}{u if u != '/' else '/'}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <priority>{p}</priority>
  </url>""" for u, p in urls)
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"écrit : sitemap.xml ({len(urls)} URLs) et robots.txt")


def all_pages():
    accueil()
    particuliers()
    professionnels()
    zones()
    contact()
    mentions()
    confidentialite()
    page_404()
    sitemap_robots()
