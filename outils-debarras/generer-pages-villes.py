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
    url = DOMAINE + page_nom(slug)
    titre = "Débarras %s (%s) : enlèvement d'encombrants en 48 h | Balayo Débarras" % (nom, dept)
    desc = ("Débarras et enlèvement d'encombrants à %s (%s) pour particuliers et professionnels. "
            "Intervention en 48 h max, dès 35 €/m³ avec nettoyage de fin de débarras inclus. Devis gratuit." % (nom, dept))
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
        <p class="lead">Particuliers et professionnels {accroche} : on vient chercher vos encombrants, on porte, on évacue vers les bonnes filières et on laisse les lieux propres. Intervention en 48 h maximum.</p>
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
        <ul class="ville-list">
          <li><b>Encombrants à l'unité</b> : canapé, matelas, frigo, lave-linge, armoire…</li>
          <li><b>Appartement ou maison</b> : avant une vente, une location ou un déménagement</li>
          <li><b>Cave, garage, grenier</b> : vidés de fond en comble</li>
          <li><b>Succession</b> : le logement d'un proche, avec respect et à votre rythme</li>
          <li><b>Logement très encombré</b> : débarras puis nettoyage approfondi</li>
          <li><b>Bureaux, commerces, réserves</b> : mobilier, archives, matériel</li>
        </ul>
      </div>
      <div>
        <h2>Un débarras adapté au terrain</h2>
        <p>{contexte}</p>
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
           contexte=e(CONTEXTE[groupe]), lignes_prix=lignes_prix, chips_v=chips_v, bloc_arr=bloc_arr, autres=autres,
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
