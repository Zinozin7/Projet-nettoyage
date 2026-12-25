"""Pages générales : accueil, particuliers, professionnels, avance immédiate, zones,
contact, pages légales, 404, sitemap et robots.txt."""
import os

import suivi

from layout import (
    SITE, SITE_VITRES, PHONE, PHONE_TEL, EMAIL, LASTMOD, P_PART, P_PRO, P_AI, P_ZONES,
    icon, check_list, section_head, faq_block, faq_schema,
    cta_final, steps_block, breadcrumb_html, breadcrumb_schema, business_schema, service_schema, page,
)
from build import write, hero, paragraphs, OUT, ai_box, OFFRE, GLASS_PRO, PRIX_PLEIN, PRIX_AI, zone_url
import content_departements
import content_villes

DEPTS = content_departements.DEPARTEMENTS
VILLES = content_villes.VILLES


def ucfirst(t):
    return t[:1].upper() + t[1:]


def cards(items):
    out = []
    for item in items:
        ic, t, txt = item[:3]
        link = item[3] if len(item) > 3 else None
        more = f'\n          <a href="{link}" class="card-link">En savoir plus {icon("arrow")}</a>' if link else ""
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
    return "\n".join(f'          <a href="{zone_url(d["slug"])}">{d["nom"]}</a>' for d in DEPTS)


def stars():
    return '<span class="note-stars" aria-hidden="true">★★★★★</span>'


# Avis réels publiés sur Google (repris tels quels de l'ancien site, ne jamais en inventer).
AVIS = [
    ("Otilia D.", "Une prestation au top ! Le résultat est incroyable, surtout pour mon four qui était bien sale et qui est maintenant comme neuf ! Un travail sérieux, soigné et vraiment efficace."),
    ("Chahrazed I.", "Très satisfaite du nettoyage de mon canapé, il est comme neuf. Très professionnel, ponctuel et sérieux. Je recommande à 100%."),
    ("Radia B.", "J'ai fait appel à cette société pour nettoyer mon matelas, qui avait plusieurs taches bien incrustées. Le résultat est bluffant : tout est parti et le matelas a retrouvé sa blancheur. Intervention rapide, bon contact et travail minutieux."),
]


def avis_block():
    items = "\n".join(f"""        <article class="service-card">
          <p class="note-stars" aria-hidden="true" style="margin-bottom:10px;">★★★★★</p>
          <p>« {t} »</p>
          <p style="margin-top:12px;font-weight:700;">{n}</p>
        </article>""" for n, t in AVIS)
    return f"""  <section class="section-tint">
    <div class="container">
      {section_head("Avis clients", "Noté 5/5 sur Google", "Ce que nos clients disent de nos interventions.")}
      <div class="services-grid">
{items}
      </div>
    </div>
  </section>"""


def vitres_box():
    return f"""  <section>
    <div class="container">
      <div class="cross-link-box" style="margin-top:0;">
        <p><strong>Besoin de faire nettoyer vos vitres ?</strong> Fenêtres, baies vitrées, vérandas et vitrines ont leur site dédié : <a href="{SITE_VITRES}/" class="text-link">Balayo Vitres</a>, avec la même avance immédiate pour les particuliers.</p>
      </div>
    </div>
  </section>"""


# ------------------------------------------------------------------ accueil
def accueil():
    body = f"""{hero("Entreprise de nettoyage · Île-de-France", "Nettoyage et ménage en Île-de-France",
        "Ménage chez vous, remise en état, entretien de bureaux et de locaux : particuliers comme professionnels, un seul interlocuteur. Chez les particuliers, l'avance immédiate divise la facture par deux.",
        [("star", "Noté 5/5 sur Google"), ("tag", "Particuliers : moitié prix grâce à l'avance immédiate"), ("check", "Devis offert")],
        path="/")}

  <section>
    <div class="container">
      {section_head("Particuliers et professionnels", "Chez vous ou dans vos locaux")}
      <div class="duo-grid">
        <a class="duo-card duo-plain" href="{P_PART}">
          <div class="duo-body">
            <span class="duo-tag">Particuliers</span>
            <h3>Ménage, remise en état, sinistres</h3>
            <p>Appartement ou maison, ponctuel ou régulier, avant un état des lieux ou après un dégât des eaux.</p>
            <span class="duo-price">Dès {PRIX_AI} avec l'avance immédiate</span>
          </div>
        </a>
        <a class="duo-card duo-plain is-pro" href="{P_PRO}">
          <div class="duo-body">
            <span class="duo-tag">Professionnels</span>
            <h3>Bureaux, locaux, fin de chantier</h3>
            <p>Entretien ponctuel ou récurrent, au moment qui vous arrange, avec facture.</p>
            <span class="duo-price">Devis sur mesure</span>
          </div>
        </a>
      </div>
    </div>
  </section>

{ai_box()}

  <section>
    <div class="container">
      <div class="zone-box">
        <h2>Toute l'Île-de-France</h2>
        <p>Basés à Lagny-sur-Marne, nous nous déplaçons de Paris au Val-d'Oise, en passant par toute la petite et la grande couronne.</p>
        <div class="city-tags">
{dept_chips()}
        </div>
        <p style="margin-top:22px;"><a href="{P_ZONES}" class="btn btn-light">Toutes nos zones d'intervention</a></p>
      </div>
    </div>
  </section>

{avis_block()}

{vitres_box()}

{cta_final("Un devis pour votre nettoyage ?", f"Réponse rapide, devis offert, aucune obligation. {stars()} Noté 5/5 sur Google.")}
"""
    schemas = [business_schema([d["nom"] for d in DEPTS]), service_schema("Nettoyage et ménage en Île-de-France", "Île-de-France")]
    write("/", page("/", "Entreprise de nettoyage et de ménage en Île-de-France | Balayo",
                    f"Entreprise de nettoyage en Île-de-France : ménage à domicile, remise en état, bureaux. Particuliers : dès {PRIX_AI} avec l'avance immédiate. Noté 5/5 sur Google.",
                    body, schemas))


# ------------------------------------------------------------------ particuliers
def particuliers():
    path = P_PART
    crumbs = [("Accueil", "/"), ("Particuliers", path)]
    faq = [
        ("Combien coûte un ménage à domicile ?",
         f"Nous travaillons au forfait, selon la surface et l'état du logement. Par exemple, pour un studio de 20 m², comptez {PRIX_PLEIN}, soit {PRIX_AI} pour vous avec l'avance immédiate du crédit d'impôt. Le devis est gratuit."),
        ("Comment fonctionne l'avance immédiate ?",
         "Balayo adhère à la coopérative Unipros, déclarée organisme de services à la personne. Une fois le ménage terminé, une demande de paiement apparaît dans votre espace Urssaf : vous l'acceptez, et seule la moitié du montant est débitée. Le service est gratuit et réservé aux particuliers, pour un ménage réalisé à leur domicile."),
        ("Faut-il fournir les produits et le matériel ?",
         "Non. Nous venons avec notre matériel et nos produits. Si vous préférez que nous utilisions certains produits (sols fragiles, allergies), dites-le nous lors du devis."),
    ]
    services = [
        ("home", "Ménage d'appartement ou de maison", "Cuisine, salle de bains, sols, poussières : un ménage complet, ponctuel ou régulier.", "/nettoyage-appartement"),
        ("key", "Remise en état avant état des lieux", "Logement remis au propre avant de rendre les clés, de vendre ou d'emménager.", "/remise-en-etat-logement"),
        ("drop", "Après un dégât des eaux", "Nettoyage et assainissement des pièces touchées, une fois la fuite réparée.", "/nettoyage-apres-degat-des-eaux"),
        ("flame", "Après un incendie", "Suie, fumée et odeurs : nettoyage des surfaces après un départ de feu.", "/nettoyage-apres-incendie"),
        ("box", "Logement Diogène", "Débarras et nettoyage d'un logement très encombré, avec discrétion.", "/nettoyage-diogene"),
        ("box", "Débarras", "Maison, appartement, cave, grenier, succession : tri, évacuation et nettoyage des lieux vidés.", "/debarras"),
        ("leaf", "Terrasse et extérieurs", "Dalles, carrelage, pierre, béton ou bois : mousse et salissures retirées, joints compris.", "/nettoyage-terrasse"),
    ]
    body = f"""{breadcrumb_html(crumbs)}
{hero("Particuliers · appartements et maisons", "Ménage à domicile en Île-de-France",
        "Ménage complet, remise en état, nettoyage après un sinistre : nous intervenons chez vous, au forfait. Avec l'avance immédiate, vous ne payez que la moitié.",
        OFFRE + [("check", "Devis gratuit")], path=path)}

{ai_box()}

  <section class="section-tint">
    <div class="container">
      {section_head("Nos prestations", "Ce que nous faisons chez vous")}
      <div class="services-grid">
{cards(services)}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Ménage complet", "Ce que comprend un ménage")}
      <div class="includes-grid">
{includes(["Cuisine et électroménager", "Salle de bains et WC", "Sols aspirés et lavés", "Poussières et surfaces", "Portes et poignées", "Plinthes et interrupteurs", "Miroirs", "Sortie des poubelles"])}
      </div>
    </div>
  </section>

{faq_block(faq, title="Questions fréquentes des particuliers")}

{vitres_box()}

{cta_final("Un devis pour le ménage de votre logement ?", "Indiquez votre commune, la surface et le type de ménage souhaité : nous vous répondons avec un devis gratuit et sans engagement.")}
"""
    schemas = [business_schema(), service_schema("Ménage à domicile pour particuliers", "Île-de-France"), breadcrumb_schema(crumbs), faq_schema(faq)]
    write(path, page(path, "Ménage à domicile en Île-de-France : −50 % | Balayo",
                     f"Ménage à domicile et remise en état en Île-de-France. Studio de 20 m² : {PRIX_PLEIN}, vous ne payez que {PRIX_AI} avec l'avance immédiate. Devis gratuit.",
                     body, schemas))


# ------------------------------------------------------------------ professionnels
def professionnels():
    path = P_PRO
    crumbs = [("Accueil", "/"), ("Professionnels", path)]
    faq = [
        ("Proposez-vous un entretien régulier ?",
         "Oui. Nous définissons ensemble les surfaces à traiter et la fréquence (chaque jour, chaque semaine, tous les quinze jours ou chaque mois). Le devis détaille le contenu de chaque passage."),
        ("À quel moment pouvez-vous intervenir ?",
         "Au moment qui vous arrange : tôt le matin, en journée, en fin de journée ou le week-end, selon votre activité et le règlement de votre immeuble."),
        ("Les entreprises ont-elles droit au crédit d'impôt ?",
         "Non. Le crédit d'impôt de 50 % et l'avance immédiate sont réservés aux particuliers, pour un ménage à leur domicile. Les professionnels reçoivent une facture pour chaque intervention."),
    ]
    services = [
        ("office", "Bureaux et sièges", "Postes de travail, salles de réunion, cuisines et sanitaires.", "/entretien-de-locaux-professionnels"),
        ("shop", "Commerces et cabinets", "Boutiques, agences, cabinets médicaux : des locaux propres avant l'arrivée des clients.", "/entretien-de-locaux-professionnels"),
        ("building", "Copropriétés", "Halls, escaliers, paliers et parties communes, à la demande du syndic.", None),
        ("sparkle", "Fin de chantier", "Poussière de travaux, traces de peinture et de plâtre retirées avant la livraison.", "/nettoyage-de-fin-de-chantier"),
        ("box", "Débarras de locaux", "Bureaux, commerces, archives : locaux vidés, encombrants évacués et lieux nettoyés.", "/debarras"),
        ("leaf", "Terrasses et cours", "Terrasses de restaurant, cours d'immeuble, abords de commerce : sols extérieurs remis au propre.", "/nettoyage-terrasse"),
    ]
    formules = [
        ("sparkle", "Intervention ponctuelle", "Avant une ouverture, un déménagement de bureaux ou après des travaux : un passage unique, sur devis."),
        ("calendar", "Passage régulier", "Un rythme fixé ensemble, ajusté selon votre activité."),
        ("clock", "Au moment qui vous arrange", "Tôt le matin, en soirée ou le week-end : vous choisissez le créneau."),
    ]
    body = f"""{breadcrumb_html(crumbs)}
{hero("Professionnels · bureaux, commerces, copropriétés", "Nettoyage de bureaux et de locaux professionnels",
        "Bureaux, commerces, cabinets, parties communes, fin de chantier : passage ponctuel ou régulier, au moment qui vous arrange.",
        [("star", "5/5 sur Google"), ("clock", "Au moment qui vous arrange"), ("file", "Facture fournie")],
        glass=GLASS_PRO, path=path)}

  <section class="section-tint">
    <div class="container">
      {section_head("Nos clients professionnels", "Des locaux propres pour vos équipes et vos clients")}
      <div class="services-grid cols-4">
{cards([s if s[3] else s[:3] for s in services])}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Nos formules", "Un nettoyage organisé autour de votre activité")}
      <div class="reasons-grid">
{reasons(formules)}
      </div>
    </div>
  </section>

{faq_block(faq, title="Questions fréquentes des professionnels")}

{cta_final("Un devis pour l'entretien de vos locaux ?", "Décrivez vos locaux, la surface et la fréquence souhaitée : nous vous répondons avec un devis gratuit et sans engagement.")}
"""
    schemas = [business_schema(), service_schema("Nettoyage de bureaux et de locaux professionnels", "Île-de-France"), breadcrumb_schema(crumbs), faq_schema(faq)]
    write(path, page(path, "Nettoyage de bureaux et locaux professionnels | Balayo",
                     "Nettoyage de bureaux, commerces, cabinets et parties communes en Île-de-France. Passage ponctuel ou régulier, au moment qui vous arrange. Devis gratuit.",
                     body, schemas))


# ------------------------------------------------------------------ avance immédiate
def avance_immediate():
    path = P_AI
    crumbs = [("Accueil", "/"), ("Avance immédiate", path)]
    etapes = [
        ("Devis gratuit", "Nous établissons un devis au forfait, selon la surface et l'état de votre logement."),
        ("Intervention", "Nous réalisons le ménage ou la remise en état chez vous, à la date convenue."),
        ("Demande de paiement", "Vous recevez la demande sur votre espace en ligne de l'Urssaf, avec le montant total et la part de l'État."),
        ("Vous réglez la moitié", "Un clic pour accepter : votre compte n'est débité que de 50 %, l'État paie le reste."),
    ]
    faq = [
        ("Qui a droit à l'avance immédiate ?",
         "Les particuliers qui font réaliser un ménage ou une remise en état à leur domicile, en résidence principale ou secondaire, en France. Il n'y a pas de condition de revenu : le crédit d'impôt existe même si vous n'êtes pas imposable."),
        ("Faut-il faire une démarche ?",
         "Une seule fois : créer ou activer votre espace particulier sur le site de l'Urssaf, avec vos coordonnées bancaires. Nous vous guidons au moment du devis."),
        ("Les entreprises peuvent-elles en profiter ?",
         "Non. L'avance immédiate et le crédit d'impôt sont réservés aux particuliers, pour des services rendus à leur domicile."),
        ("Et si je préfère le crédit d'impôt classique ?",
         "Bien sûr : vous payez l'intervention en totalité, et la moitié vous revient l'an prochain sous forme de crédit d'impôt, après votre déclaration."),
    ]
    steps = "\n".join(f"""        <div class="step-card">
          <span class="step-number">{i}</span>
          <h3>{t}</h3>
          <p>{d}</p>
        </div>""" for i, (t, d) in enumerate(etapes, 1))
    body = f"""{breadcrumb_html(crumbs)}
{hero("Particuliers · crédit d'impôt de 50 %", "L'avance immédiate : vous ne payez que la moitié",
        "Avec l'avance immédiate, le crédit d'impôt de 50 % est déduit dès le paiement. Pas d'avance de frais, rien à attendre de vos impôts l'année suivante.",
        OFFRE + [("check", "Sans condition de revenu")], image=False, path=path)}

  <section class="section-tint">
    <div class="container">
      {section_head("Calculez", "Combien allez-vous payer ?", "Indiquez le montant d'une prestation : vous voyez tout de suite ce qui reste à votre charge.")}
      <div class="calc-box">
        <label for="calc-prix">Montant de la prestation (€)</label>
        <input type="number" id="calc-prix" min="0" step="10" value="200" inputmode="numeric">
        <div class="calc-result">
          <div><span class="ai-label">Part de l'État</span><strong id="calc-etat">100 €</strong></div>
          <div><span class="ai-label">Vous payez</span><strong id="calc-vous" class="calc-vous">100 €</strong></div>
        </div>
        <p class="form-note">Exemple : un studio de 20 m² au forfait de {PRIX_PLEIN}, vous payez {PRIX_AI}.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Comment ça marche", "Quatre étapes, sans paperasse")}
      <div class="steps-grid">
{steps}
      </div>
    </div>
  </section>

{ai_box("Un service gratuit, réservé aux particuliers", lien=False, etapes=False)}

{faq_block(faq, title="Vos questions sur l'avance immédiate")}

{cta_final("Prêt à ne payer que la moitié ?", "Demandez votre devis gratuit : nous vous expliquons l'avance immédiate au moment du devis.")}
"""
    extra = """
<script>
document.addEventListener('DOMContentLoaded', function () {
  var i = document.getElementById('calc-prix');
  if (!i) return;
  var f = function (n) { return (Math.round(n * 100) / 100).toLocaleString('fr-FR') + ' €'; };
  function maj() { var v = parseFloat(i.value) || 0; document.getElementById('calc-etat').textContent = f(v / 2); document.getElementById('calc-vous').textContent = f(v / 2); }
  i.addEventListener('input', maj); maj();
});
</script>"""
    schemas = [business_schema(), breadcrumb_schema(crumbs), faq_schema(faq)]
    write(path, page(path, "Avance immédiate : −50 % sur votre ménage | Balayo",
                     "Avance immédiate du crédit d'impôt : vous ne payez que 50 % de votre ménage à domicile, sans avance de frais. Calculez ce qui reste à votre charge.",
                     body, schemas, extra_head=extra))


# ------------------------------------------------------------------ zones
def zones():
    path = P_ZONES
    crumbs = [("Accueil", "/"), ("Zones d'intervention", path)]
    dcards = "\n".join(f"""        <a class="city-card" href="{zone_url(d['slug'])}">
          <span class="dept">{d['h1'].split('(')[-1].rstrip(')') if '(' in d['h1'] else d['numero']}</span>
          <h3>{d['nom']}</h3>
          <p>{ucfirst(d['eyebrow'].split('·', 1)[-1].strip())}</p>
        </a>""" for d in DEPTS)
    vcards = "\n".join(f"""        <a class="city-card" href="{zone_url(v['slug'])}">
          <span class="dept">{v['dept_nom']}</span>
          <h3>{v['nom']}</h3>
          <p>{v['carte']}</p>
        </a>""" for v in VILLES)
    body = f"""{breadcrumb_html(crumbs)}
  <section class="hero" style="padding-bottom:60px;">
    <div class="container hero-grid hero-grid-solo">
      <div class="hero-text">
        <span class="eyebrow">Zones d'intervention</span>
        <h1>Nos zones d'intervention <b>en Île-de-France</b></h1>
        <p class="lead">Depuis notre siège de Lagny-sur-Marne, nous assurons le ménage et le nettoyage dans les huit départements d'Île-de-France. Choisissez votre département ou votre ville.</p>
        <div class="cta-row">
          <a href="/contact" class="btn btn-primary">Demander un devis gratuit</a>
          <a href="tel:{PHONE_TEL}" class="btn btn-outline">Appeler le {PHONE}</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section-tint" style="padding-top:60px;">
    <div class="container">
      {section_head("Départements", "Les 8 départements d'Île-de-France")}
      <div class="city-grid cols-4">
{dcards}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Villes", "Nos pages villes", "Les communes où nous intervenons le plus souvent.")}
      <div class="city-grid cols-4">
{vcards}
      </div>
      <div class="cross-link-box">
        <p><strong>Votre commune n'a pas encore de page ?</strong> Nous intervenons dans toute l'Île-de-France : indiquez simplement votre adresse dans votre <a href="/contact" class="text-link">demande de devis</a>.</p>
      </div>
    </div>
  </section>

{cta_final("Un devis pour votre nettoyage ?")}
"""
    schemas = [business_schema([d["nom"] for d in DEPTS]), breadcrumb_schema(crumbs)]
    write(path, page(path, "Zones d'intervention en Île-de-France : 8 départements | Balayo",
                     "Ménage et nettoyage à Paris, en Seine-et-Marne, Yvelines, Essonne, Hauts-de-Seine, Seine-Saint-Denis, Val-de-Marne et Val-d'Oise. Devis gratuit.",
                     body, schemas))


# ------------------------------------------------------------------ contact
def contact():
    path = "/contact"
    crumbs = [("Accueil", "/"), ("Contact", path)]
    dept_opts = "\n".join(f'              <option value="{d["nom"]}">{d["nom"]}</option>' for d in DEPTS)
    body = f"""{breadcrumb_html(crumbs)}
  <section class="hero" style="padding-bottom:40px;">
    <div class="container hero-grid hero-grid-solo">
      <div class="hero-text">
        <span class="eyebrow">Devis gratuit</span>
        <h1>Demandez votre <b>devis gratuit</b></h1>
        <p class="lead">Dites-nous qui vous êtes et ce dont vous avez besoin : nous revenons vers vous rapidement. Vous pouvez aussi appeler le <a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a>.</p>
      </div>
    </div>
  </section>

  <section class="section-tint" style="padding-top:40px;">
    <div class="container split" style="align-items:flex-start;">
      <div>
        <div class="form-success" id="form-success">Merci, votre demande a bien été envoyée. Nous revenons vers vous très rapidement.</div>
        <div class="form-success form-error" id="form-error">L'envoi n'a pas abouti. Réessayez dans un instant ou appelez-nous au <a href="tel:{PHONE_TEL}">{PHONE}</a>.</div>
        <form class="contact-form" action="https://api.web3forms.com/submit" method="POST">
          <input type="hidden" name="access_key" value="077a16c6-12c8-4e26-9a6e-1c032449a65b">
          <input type="hidden" name="subject" value="Nouvelle demande de devis - Balayo Nettoyage">
          <input type="hidden" name="from_name" value="Site Balayo Nettoyage">
          <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
          <fieldset class="choice-row">
            <legend>Vous êtes</legend>
            <label class="choice"><input type="radio" name="client" value="Particulier" checked><span><strong>Un particulier</strong>Appartement ou maison, −50 % avec l'avance immédiate</span></label>
            <label class="choice"><input type="radio" name="client" value="Professionnel"><span><strong>Un professionnel</strong>Bureaux, commerce, copropriété, chantier</span></label>
          </fieldset>
          <div class="form-row">
            <label for="cf-besoin">Votre besoin</label>
            <select id="cf-besoin" name="besoin">
              <option data-for="Particulier">Ménage à domicile</option>
              <option data-for="Particulier">Remise en état / état des lieux</option>
              <option data-for="Particulier">Après dégât des eaux</option>
              <option data-for="Particulier">Après incendie</option>
              <option data-for="Particulier">Logement Diogène</option>
              <option>Débarras</option>
              <option data-for="Professionnel">Bureaux ou locaux</option>
              <option data-for="Professionnel">Commerce ou cabinet</option>
              <option data-for="Professionnel">Parties communes</option>
              <option data-for="Professionnel">Fin de chantier</option>
              <option>Autre</option>
            </select>
          </div>
          <div class="form-row">
            <label for="cf-name">Nom</label>
            <input type="text" id="cf-name" name="nom" autocomplete="name" required>
          </div>
          <div class="form-row">
            <label for="cf-contact">Téléphone ou e-mail</label>
            <input type="text" id="cf-contact" name="telephone_ou_email" required placeholder="Pour vous recontacter" autocapitalize="off" spellcheck="false">
            <small class="form-hint" id="cf-contact-err" hidden>Indiquez un numéro de téléphone ou une adresse e-mail valide.</small>
          </div>
          <div class="form-row">
            <label for="cf-city">Commune</label>
            <input type="text" id="cf-city" name="commune" autocomplete="address-level2" required>
          </div>
          <div class="form-row">
            <label for="cf-message">Votre message (facultatif)</label>
            <textarea id="cf-message" name="message" rows="3" placeholder="Surface, état du logement ou des locaux, date souhaitée..."></textarea>
          </div>
          <button type="submit" class="btn btn-primary">Envoyer ma demande de devis</button>
          <p class="form-note">Vos informations servent uniquement à répondre à votre demande. Voir notre <a href="/politique-de-confidentialite" class="text-link">politique de confidentialité</a>.</p>
        </form>
      </div>

      <div>
        <h2>Nos coordonnées</h2>
        <ul class="check-list" style="margin-top:24px;">
          <li>{icon("phone")}<a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a></li>
          <li>{icon("pin")}<span>Siège : 28 avenue de la Victoire, 77400 Lagny-sur-Marne</span></li>
          <li>{icon("home")}<span>Intervention dans toute l'Île-de-France</span></li>
        </ul>
        <div style="margin-top:36px;">
          <h3>Pour un devis précis, indiquez-nous</h3>
          {check_list(["Votre commune et le type de lieu", "La surface et le nombre de pièces", "L'état général et la date souhaitée", "Pour les professionnels : la fréquence souhaitée"])}
        </div>
        <div style="margin-top:36px;">
          <p>Particulier ? Découvrez <a href="{P_AI}" class="text-link">l'avance immédiate</a> : vous ne payez que la moitié. Pour vos vitres, rendez-vous sur <a href="{SITE_VITRES}/" class="text-link">Balayo Vitres</a>.</p>
        </div>
      </div>
    </div>
  </section>
"""
    extra = """
<script>
document.addEventListener('DOMContentLoaded', function () {
  var ok = document.getElementById('form-success');
  function merci() { if (ok) { ok.classList.add('is-visible'); ok.scrollIntoView({block: 'center', behavior: 'smooth'}); } }
  if (/[?&]envoye=1/.test(location.search)) merci();
  var form = document.querySelector('.contact-form');
  if (!form) return;
  // « Vous êtes » : n'affiche que les besoins qui correspondent.
  var sel = document.getElementById('cf-besoin');
  function filtre() {
    var qui = form.querySelector('input[name=client]:checked').value, first = null;
    Array.prototype.forEach.call(sel.options, function (o) {
      var f = o.getAttribute('data-for'); var vis = !f || f === qui;
      o.hidden = !vis; o.disabled = !vis; if (vis && !first) first = o;
    });
    if (sel.selectedOptions[0] && sel.selectedOptions[0].disabled) sel.value = first.value;
  }
  form.querySelectorAll('input[name=client]').forEach(function (r) { r.addEventListener('change', filtre); });
  filtre();
  if (!window.fetch) return;
  var cc = document.getElementById('cf-contact'), ce = document.getElementById('cf-contact-err');
  function contactOk() {
    var v = (cc.value || '').trim();
    return v.indexOf('@') > -1 ? /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v) : v.replace(/[^0-9]/g, '').length >= 9;
  }
  cc.addEventListener('input', function () { if (contactOk()) { ce.hidden = true; cc.removeAttribute('aria-invalid'); } });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!contactOk()) { ce.hidden = false; cc.setAttribute('aria-invalid', 'true'); cc.focus(); return; }
    var cv = cc.value.trim();
    if (cv.indexOf('@') > -1) { var em = document.createElement('input'); em.type = 'hidden'; em.name = 'email'; em.value = cv; form.appendChild(em); setTimeout(function () { em.remove(); }, 0); }
    var btn = form.querySelector('button[type=submit]');
    var label = btn.textContent;
    var data = new FormData(form);
    btn.disabled = true; btn.textContent = 'Demande envoyée';
    form.reset(); filtre(); merci();
    fetch(form.action, {
      method: 'POST', headers: {'Accept': 'application/json'}, body: data, keepalive: true
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (d.success !== true) throw new Error('envoi');
      if (window.balayoConv) window.balayoConv('form');
    }).catch(function () {
      data.forEach(function (v, k) { var f = form.elements[k]; if (f && f.type !== 'hidden' && f.type !== 'checkbox' && f.type !== 'radio' && !(f instanceof RadioNodeList)) f.value = v; });
      if (ok) { ok.classList.remove('is-visible'); }
      var err = document.getElementById('form-error');
      if (err) { err.classList.add('is-visible'); err.scrollIntoView({block: 'center', behavior: 'smooth'}); }
      btn.disabled = false; btn.textContent = label;
    });
  });
});
</script>"""
    write(path, page(path, "Devis gratuit : ménage et nettoyage en Île-de-France | Balayo",
                     "Devis gratuit pour un ménage à domicile, une remise en état ou le nettoyage de vos locaux en Île-de-France. Formulaire ou téléphone au 07 86 43 80 05.",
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
    write(path, page(path, f"{title} | Balayo", desc or f"{title} du site Balayo.", body, [breadcrumb_schema(crumbs)]))


def mentions():
    legal("/mentions-legales", "Mentions légales", "Mentions légales", f"""      <h2>Éditeur du site</h2>
      <p>
        Nom commercial : Balayo<br>
        Dénomination sociale : Flow Digital Resell<br>
        Forme juridique : SASU au capital social de 2 200 €<br>
        RCS Meaux 953 791 860<br>
        SIRET : 953 791 860 00026<br>
        Adresse du siège : 28 avenue de la Victoire, 77400 Lagny-sur-Marne<br>
        Téléphone : <a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a><br>
        E-mail : <a href="mailto:{EMAIL}" class="text-link">{EMAIL}</a>
      </p>
      <h2>Services à la personne</h2>
      <p>Balayo exerce ses prestations de services à la personne en tant que membre de la coopérative <a href="https://unipros.coop/" class="text-link" target="_blank" rel="noopener">Unipros</a> (SAS coopérative à capital variable, 142 rue de Rivoli, 75001 Paris, RCS Paris 850 484 650), organisme de services à la personne déclaré sous le n° SAP850484650. Les devis et factures ouvrant droit au crédit d'impôt et à l'avance immédiate sont émis par l'intermédiaire de cette coopérative.</p>
      <h2>Directeur de la publication</h2>
      <p>Ali Boudellal, président de Flow Digital Resell</p>
      <h2>Hébergement du site</h2>
      <p>
        Hébergeur : GitHub, Inc. (service GitHub Pages)<br>
        Adresse : 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis<br>
        Site : <a href="https://github.com" class="text-link" rel="nofollow">github.com</a>
      </p>
      <h2>Propriété intellectuelle</h2>
      <p>L'ensemble des contenus présents sur ce site (textes, mises en page, éléments graphiques, photographies) est la propriété de Balayo, sauf mention contraire. Toute reproduction, totale ou partielle, sans autorisation préalable est interdite.</p>
      <h2>Données personnelles</h2>
      <p>Les informations transmises via le formulaire de contact sont utilisées uniquement pour répondre à votre demande de devis ou de renseignement. Pour en savoir plus, consultez notre <a href="/politique-de-confidentialite" class="text-link">politique de confidentialité</a>.</p>""",
          "Mentions légales du site Balayo : éditeur Flow Digital Resell (SASU), siège à Lagny-sur-Marne, hébergement et propriété intellectuelle.")


def confidentialite():
    legal("/politique-de-confidentialite", "Politique de confidentialité", "Politique de confidentialité", f"""      <p>Cette page explique quelles données sont collectées sur le site Balayo, pour quelle raison, et comment exercer vos droits.</p>
      <h2>Responsable du traitement</h2>
      <p>Balayo (Flow Digital Resell, SASU), 28 avenue de la Victoire, 77400 Lagny-sur-Marne, est responsable du traitement des données collectées via ce site.</p>
      <h2>Données collectées</h2>
      <p>Lorsque vous utilisez notre formulaire de demande de devis, nous collectons les informations que vous saisissez : type de client, besoin, nom, numéro de téléphone, adresse e-mail (facultative), département, commune, surface et contenu de votre message.</p>
      <h2>Finalité de la collecte</h2>
      <p>Ces informations sont utilisées uniquement pour répondre à votre demande de devis ou de renseignement, et pour organiser une éventuelle intervention.</p>
      <h2>Transmission du formulaire</h2>
      <p>Le formulaire est transmis par e-mail via le service Web3Forms (web3forms.com), qui achemine votre message jusqu'à notre adresse.</p>
      <h2>Durée de conservation</h2>
      <p>Les données transmises via le formulaire sont conservées pendant le temps nécessaire au traitement de votre demande de devis puis, si une prestation est réalisée, pendant toute la durée de la relation commerciale. Elles sont ensuite archivées pendant la durée imposée par les obligations légales et comptables.</p>
      <p>Si votre demande n'aboutit pas à une prestation, vos données de prospect sont conservées au maximum 3 ans à compter de notre dernier contact, puis supprimées. Cette durée peut être ajustée sur simple demande de votre part.</p>
      <h2>Destinataires des données</h2>
      <p>Vos données sont destinées à Balayo et ne sont ni vendues ni transmises à des tiers à des fins commerciales.</p>
      <h2>Vos droits</h2>
      <p>Conformément à la réglementation en vigueur, vous disposez d'un droit d'accès, de rectification et de suppression de vos données personnelles. Pour exercer ces droits, contactez-nous au <a href="tel:{PHONE_TEL}" class="text-link">{PHONE}</a>, via notre <a href="/contact" class="text-link">formulaire de contact</a> ou par courrier à l'adresse du siège.</p>
{suivi.texte_confidentialite()}""",
          "Politique de confidentialité de Balayo : données du formulaire de devis, durée de conservation et exercice de vos droits.")


def page_404():
    body = f"""  <section class="hero">
    <div class="container hero-grid hero-grid-solo">
      <div class="hero-text">
        <span class="eyebrow">Page introuvable</span>
        <h1>Cette page <b>n'existe pas</b></h1>
        <p class="lead">Le lien que vous avez suivi est peut-être ancien ou incomplet. Vous pouvez revenir à l'accueil, consulter nos zones d'intervention ou demander directement un devis.</p>
        <div class="cta-row">
          <a href="/" class="btn btn-primary">Retour à l'accueil</a>
          <a href="{P_ZONES}" class="btn btn-outline">Zones d'intervention</a>
        </div>
      </div>
    </div>
  </section>
"""
    html = page("/404", "Page introuvable | Balayo", "Cette page n'existe pas.", body, noindex=True)
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("écrit : /404.html")


def sitemap_robots():
    import situations
    urls = [("/", "1.0"), (P_PART, "0.9"), (P_PRO, "0.9"), (P_AI, "0.8"), (P_ZONES, "0.8")]
    urls += [(zone_url(d["slug"]), "0.8") for d in DEPTS]
    urls += [(zone_url(v["slug"]), "0.7") for v in VILLES]
    urls += [(s["path"], "0.7") for s in situations.SITUATIONS]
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


# Anciennes adresses du site balayo.fr (GoHighLevel) -> nouvelles pages.
# GitHub Pages ne fait pas de redirection serveur : page légère avec canonical + redirection immédiate.
ANCIENNES = {
    "/accueil-3092": "/",
    "/home": "/",
    "/logement": P_PART,
    "/nettoyage-de-logement": P_PART,
    "/entretien-de-locaux": "/entretien-de-locaux-professionnels",
    "/contactez-nous": "/contact",
    "/nettoyage-canape-saint-etienne-6956": "/",
    "/nettoyage-matelas-saint-etienne-6600": "/",
    "/nettoyage-tapis-saint-etienne-2076": "/",
}


def redirections():
    for old, new in ANCIENNES.items():
        url = SITE + new
        html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Balayo</title>
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}" + location.search + location.hash);</script>
</head>
<body><p><a href="{new}">Continuer vers la page</a></p></body>
</html>
"""
        with open(os.path.join(OUT, old.strip("/") + ".html"), "w", encoding="utf-8") as f:
            f.write(html)
    print(f"écrit : {len(ANCIENNES)} redirections d'anciennes adresses")


def all_pages():
    import situations
    situations.all_situations()
    accueil()
    particuliers()
    professionnels()
    avance_immediate()
    zones()
    contact()
    mentions()
    confidentialite()
    page_404()
    redirections()
    sitemap_robots()
