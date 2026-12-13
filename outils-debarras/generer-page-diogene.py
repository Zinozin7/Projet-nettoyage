# -*- coding: utf-8 -*-
"""Génère la page « Débarras Diogène » (balayo-debarras/debarras-diogene.html).

Usage : python3 outils-debarras/generer-page-diogene.py
(à lancer après generer-pages-villes.py, qui réécrit le plan du site)
"""
import json, os

import runpy
V = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "generer-pages-villes.py"), run_name="lib")

ROOT, DOMAINE, e = V["ROOT"], V["DOMAINE"], V["e"]
TEL, TEL_AFF = V["TEL"], V["TEL_AFF"]
FICHIER = "debarras-diogene.html"
URL = DOMAINE + FICHIER
NETTOYAGE = "https://nettoyage-94.fr/nettoyage-diogene"

FAQ = [
    ("Combien coûte un débarras Diogène ?",
     "Uniquement sur devis, après une visite ou à partir de photos. Le débarras est calculé au volume (dès 35 € par m³), en tenant compte de l'accès, de l'étage et du type de déchets. Le nettoyage approfondi et la désinfection sont chiffrés à part, dans le même devis."),
    ("Qui peut demander l'intervention ?",
     "L'occupant du logement, ou une personne habilitée à agir pour lui ou pour le bien : un proche, le propriétaire, un tuteur ou curateur, le syndic ou le bailleur selon les cas. Nous vérifions avec vous qui donne l'accord avant d'intervenir."),
    ("Faut-il trier avant votre passage ?",
     "Non, le tri fait partie de notre travail. En revanche, si vous voulez conserver des objets ou des papiers, récupérez-les avant l'intervention : nous évacuons tout le reste."),
    ("Combien de temps dure l'intervention ?",
     "Cela dépend du volume et de l'état du logement : de quelques heures pour une pièce à plusieurs jours pour un logement entièrement rempli. Le devis indique la durée prévue. Nous démarrons au plus tard 48 heures après la validation du devis."),
    ("Que faites-vous des déchets dangereux ?",
     "Les déchets dangereux (produits chimiques, seringues, amiante…) suivent des filières spécialisées. Signalez-les au devis si vous en avez connaissance. En cas de nuisibles, un traitement par une entreprise spécialisée peut être nécessaire avant l'intervention : nous vous le disons dès la visite."),
    ("Le voisinage sera-t-il au courant ?",
     "Nous intervenons avec discrétion : pas de commentaires, pas de photos partagées, une évacuation rapide. Les photos avant / après ne servent qu'à vous rendre compte du travail."),
]

ETAPES = [
    ("Premier échange confidentiel", "Par téléphone, WhatsApp ou formulaire. Vous expliquez la situation, sans avoir à vous justifier. Quelques photos suffisent souvent ; sinon, on passe sur place."),
    ("Devis détaillé", "Volume, accès, état du logement, type de déchets : tout est écrit. Le débarras et le nettoyage approfondi apparaissent sur le même devis."),
    ("Tri et évacuation", "On trie sur place, on évacue vers les bonnes filières (déchèterie, recyclage, filières spécialisées) et on protège les parties communes."),
    ("Nettoyage et désinfection", "Après le débarras, nos équipes nettoyage Balayo remettent le logement en état : sols, cuisine, sanitaires, désinfection."),
]

PUBLIC = [
    ("Familles et proches", "Un parent, un frère, une amie vit dans un logement devenu impraticable, ou le logement doit être vidé après un décès."),
    ("Propriétaires et bailleurs", "Un logement loué à remettre en état avant une relocation ou une vente."),
    ("Syndics et gestionnaires", "Un logement qui pose problème dans l'immeuble : odeurs, nuisibles, risque pour les parties communes."),
    ("Tuteurs et curateurs", "Une intervention à organiser pour une personne protégée, en lien avec elle et ses proches."),
]


def construire():
    head_links, corps_debut, pied = V["gabarit"]()
    titre = "Débarras syndrome de Diogène à Paris et en Île-de-France | Balayo Débarras"
    desc = ("Débarras de logement Diogène ou très encombré à Paris et en Île-de-France : intervention discrète, tri, évacuation, "
            "puis nettoyage approfondi et désinfection par la même entreprise. Devis gratuit.")
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": "Débarras syndrome de Diogène",
         "serviceType": "Débarras de logement très encombré", "url": URL,
         "provider": {"@type": "LocalBusiness", "name": "Balayo Débarras", "telephone": "+33786438005", "url": DOMAINE},
         "areaServed": {"@type": "AdministrativeArea", "name": "Île-de-France"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOMAINE},
            {"@type": "ListItem", "position": 2, "name": "Débarras Diogène", "item": URL}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]},
    ]
    ld_html = "\n".join('<script type="application/ld+json">\n%s\n</script>' % json.dumps(x, ensure_ascii=False, indent=1) for x in ld)

    etapes = "".join('\n          <li><span class="n">%d</span><div><b>%s</b><p>%s</p></div></li>' % (i + 1, e(t), e(d)) for i, (t, d) in enumerate(ETAPES))
    public = "".join('\n        <div><h3>%s</h3><p>%s</p></div>' % (e(t), e(d)) for t, d in PUBLIC)
    faq = "\n".join('        <details><summary>%s</summary><p>%s</p></details>' % (e(q), e(r)) for q, r in FAQ)

    corps = """<main class="ville diog">
  <section class="ville-hero">
    <div class="container ville-hero-grid">
      <div>
        <nav class="fil" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a> › <a href="index.html#prestations">Prestations</a> › <span>Débarras Diogène</span></nav>
        <h1>Débarras Diogène et logement très encombré</h1>
        <p class="lead">À Paris et dans toute l'Île-de-France, on vide les logements où les objets et les déchets se sont accumulés, avec discrétion et sans jugement. Puis nos équipes nettoyage Balayo remettent les lieux en état : une seule entreprise, un seul devis.</p>
        <div class="cta-row">
          <a href="index.html#devis" class="btn btn-dark">Demander un devis confidentiel</a>
          <a href="tel:{tel}" class="btn btn-line">Appeler le {tel_aff}</a>
        </div>
        <p class="tel-txt">Vous pouvez aussi envoyer quelques photos par WhatsApp au {tel_aff}.</p>
      </div>
      <aside class="ville-card">
        <span class="tag">Débarras + nettoyage</span>
        <strong>Une seule équipe, du tri à la désinfection</strong>
        <ul>
          <li>Discrétion vis-à-vis du voisinage</li>
          <li>Devis gratuit sur photos ou sur place</li>
          <li>Évacuation vers les filières adaptées</li>
          <li>Nettoyage approfondi et désinfection</li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="ville-sec">
    <div class="container ville-cols">
      <div>
        <h2>Une situation délicate, traitée avec respect</h2>
        <p>On parle de syndrome de Diogène quand une personne accumule chez elle des objets ou des déchets et laisse son logement se dégrader, souvent sans demander d'aide. Pour les proches, c'est une situation lourde, parfois honteuse à raconter.</p>
        <p>Notre rôle n'est pas de juger. On écoute, on évalue ce qu'il y a à faire, et on prend en charge tout le travail physique : le tri, le portage, l'évacuation et le nettoyage. Vous n'avez rien à préparer.</p>
        <p>Le même principe vaut pour un logement très encombré après un décès, une hospitalisation longue ou des années d'accumulation.</p>
      </div>
      <div>
        <h2>Comment se passe l'intervention</h2>
        <ol class="diog-steps">{etapes}
        </ol>
      </div>
    </div>
  </section>

  <section class="ville-sec alt">
    <div class="container">
      <h2>Qui fait appel à nous ?</h2>
      <div class="diog-public">{public}
      </div>
    </div>
  </section>

  <section class="ville-prix">
    <div class="container ville-cols">
      <div>
        <h2>Un prix sur devis, sans surprise</h2>
        <p>Chaque situation est différente : un logement Diogène ne se chiffre pas sur un tarif affiché. Le devis est gratuit et détaillé, établi après une visite ou à partir de photos.</p>
        <ul class="prix-list">
          <li><span>Débarras, au volume</span><b>dès 35 € / m³</b></li>
          <li><span>Nettoyage approfondi et désinfection</span><b>sur devis</b></li>
          <li><span>Accès, étage, type de déchets</span><b>pris en compte au devis</b></li>
        </ul>
        <a href="index.html#devis" class="btn btn-mou">Demander mon devis</a>
      </div>
      <div class="clean-levels ville-clean">
        <div class="lvl inc">
          <span class="tag">Dans le même devis</span>
          <h3>Débarras complet</h3>
          <ul><li>Tri sur place</li><li>Portage et évacuation</li><li>Filières adaptées, y compris spécialisées</li><li>Nettoyage de fin de débarras</li></ul>
        </div>
        <div class="lvl opt">
          <span class="tag">Remise en état</span>
          <h3>Nettoyage approfondi</h3>
          <ul><li>Cuisine et sanitaires</li><li>Sols, murs lessivables, menuiseries</li><li>Désinfection du logement</li></ul>
          <p class="lien-net"><a href="{nettoyage}">Voir notre service nettoyage Diogène →</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="ville-sec">
    <div class="container">
      <h2 class="center">Questions fréquentes</h2>
      <div class="faq">
{faq}
      </div>
    </div>
  </section>

  <section class="ville-cta">
    <div class="container">
      <h2>Parlons-en, en toute confidentialité.</h2>
      <div class="cta-row">
        <a href="index.html#devis" class="btn btn-dark">Demander un devis confidentiel</a>
        <a href="tel:{tel}" class="btn btn-line-light">Appeler le {tel_aff}</a>
      </div>
      <p class="autres">Nous intervenons à Paris et dans toute l'Île-de-France : {villes}</p>
    </div>
  </section>
</main>
""".format(tel=TEL, tel_aff=TEL_AFF, etapes=etapes, public=public, faq=faq, nettoyage=NETTOYAGE,
           villes=" · ".join('<a href="%s">%s</a>' % (V["page_nom"](s), e(n)) for s, n, *_ in V["VILLES"]))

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
""".format(titre=e(titre), desc=e(desc), url=URL, head_links=head_links, ld=ld_html)
    open(os.path.join(ROOT, FICHIER), "w", encoding="utf-8").write(tete + corps_debut + corps + pied)

    # plan du site
    p = os.path.join(ROOT, "sitemap.xml")
    sm = open(p, encoding="utf-8").read()
    if URL not in sm:
        sm = sm.replace("  <url><loc>%s</loc></url>\n" % DOMAINE, "  <url><loc>%s</loc></url>\n  <url><loc>%s</loc></url>\n" % (DOMAINE, URL), 1)
        open(p, "w", encoding="utf-8").write(sm)
    print("Page Diogène générée")


if __name__ == "__main__":
    construire()
