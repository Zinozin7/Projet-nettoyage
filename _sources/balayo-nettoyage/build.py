"""Génère les pages du site de nettoyage généraliste Balayo dans ../../balayo-nettoyage/.

Usage : python3 build.py && rm -rf __pycache__
Même méthode que le site vitres : textes des départements et des villes dans content_*.py,
pages par situation dans situations.py, pages générales dans pages.py.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from layout import (  # noqa: E402
    rappel_form,
    PHONE, PHONE_TEL, P_AI, P_ZONES, icon, check_list, section_head, faq_block, faq_schema,
    cta_final, breadcrumb_html, breadcrumb_schema, business_schema, service_schema, page,
)
from visuels import visuel  # noqa: E402
import content_departements  # noqa: E402
import content_villes  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "balayo-nettoyage")


def write(path, html):
    # Fichiers à plat (page.html) : GitHub Pages sert /page sans redirection.
    name = path.strip("/")
    target = os.path.join(OUT, (name or "index") + ("" if name.endswith(".html") else ".html"))
    with open(target, "w", encoding="utf-8") as f:
        f.write(html)
    print("écrit :", path)


def h1_html(h1):
    """Met en gras la partie locale du titre : « Entreprise de nettoyage <b>à Lagny</b> »."""
    m = re.match(r"((?:Entreprise de nettoyage|Nettoyage et ménage|Ménage à domicile)(?: pour les \w+)?)\s+(.*)", h1)
    if m:
        return f"{m.group(1)} <b>{m.group(2)}</b>"
    if " : " in h1:
        x, y = h1.split(" : ", 1)
        return f"{x} : <b>{y}</b>"
    return h1


# ------------------------------------------------------------ prix et avance immédiate
# Exemple affiché : studio de 20 m² au forfait (prix confirmés par l'utilisateur le 19 déc. 2026).
PRIX_PLEIN = "200 €"
PRIX_AI = "100 €"
EXEMPLE = "Exemple : studio de 20 m²"

GLASS = ("★★★★★ 5/5", "Avis Google"), (f"Particuliers : dès {PRIX_AI}", "avec l'avance immédiate")
GLASS_PRO = ("★★★★★ 5/5", "Avis Google"), ("Ponctuel ou récurrent", "devis sur mesure")
OFFRE = [("star", "Noté 5/5 sur Google"), ("tag", "Particuliers : moitié prix grâce à l'avance immédiate")]

COURT = "Adhérent de la coopérative Unipros, déclarée organisme de services à la personne, Balayo applique l'avance immédiate : chez les particuliers, l'État prend en charge la moitié du prix au moment même où vous réglez."


def reassurance_locale(items):
    """Garde l'argument local du bandeau, ajoute la note Google et le prix."""
    return [items[0]] + OFFRE


def ai_box(titre="Vous ne payez que la moitié", texte=None, etapes=True, alt=True, lien=True, prix=True, note="Pour les particuliers : ménage et remise en état à domicile"):
    texte = texte or "Balayo adhère à la coopérative Unipros, déclarée organisme de services à la personne. Pour un ménage chez vous, la réduction d'impôt de 50 % s'applique donc directement sur votre règlement grâce à l'avance immédiate : vous n'avancez pas la totalité et vous n'attendez pas votre déclaration de revenus."
    ol = """
          <ol class="ai-steps">
            <li><strong>Un devis gratuit</strong> : un forfait calculé sur la surface et l'état des pièces</li>
            <li><strong>Le ménage</strong> est réalisé à votre domicile, à la date choisie</li>
            <li><strong>Une validation en ligne</strong> : la demande arrive dans votre espace Urssaf, et seule votre moitié est débitée</li>
          </ol>""" if etapes else ""
    alt_p = """
          <p class="ai-alt">Vous aimez mieux le crédit d'impôt habituel ? Aucun souci : vous payez la totalité, puis l'administration vous rend 50 % l'an prochain, après votre déclaration de revenus.</p>""" if alt else ""
    more = f"""
          <p style="margin-top:18px;"><a href="{P_AI}" class="btn btn-light">Comprendre l'avance immédiate</a></p>""" if lien else ""
    ex, plein, reste = prix if isinstance(prix, tuple) else (EXEMPLE, PRIX_PLEIN, PRIX_AI)
    bloc_prix = f"""          <span class="ai-label">{ex}</span>
          <span class="ai-old">{plein}</span>
          <span class="ai-label">Vous payez</span>
          <span class="ai-new">{reste}</span>""" if prix else """          <span class="ai-label">Vous payez</span>
          <span class="ai-new">50 %</span>"""
    return f"""  <section>
    <div class="container">
      <div class="ai-box">
        <div>
          <span class="eyebrow">Particuliers · l'avance immédiate en pratique</span>
          <h2>{titre}</h2>
          <p>{texte}</p>{ol}{alt_p}{more}
        </div>
        <div class="ai-price">
{bloc_prix}
          <span class="ai-note">la seconde moitié est réglée par l'État (Urssaf)</span>
          <span class="ai-note">{note}</span>
        </div>
      </div>
    </div>
  </section>"""


def hero(eyebrow, h1, lead, reassurance, image=True, alt="", glass=GLASS, path=None, rappel=False):
    v = visuel(path, alt)
    if v is None:
        image = False
        v = ("", 0, 0, "", False)
    src, w, h, alt, large = v
    carte = "" if large else f'\n        <div class="glass-card"><span><strong>{glass[0][0]}</strong>{glass[0][1]}</span><span><strong>{glass[1][0]}</strong>{glass[1][1]}</span></div>'
    items = "\n".join(f"          <li>{icon(i)}{t}</li>" for i, t in reassurance)
    media = f"""
      <div class="hero-media{' is-wide' if large else ''}">
        <a href="{src}" class="hero-zoom" aria-label="Agrandir la photo : {alt}"><img src="{src}" srcset="{src[:-4]}-800.jpg 800w, {src[:-4]}-1200.jpg 1200w, {src} {w}w" sizes="(max-width: 900px) 92vw, 560px" alt="{alt}" width="{w}" height="{h}" fetchpriority="high"><span class="zoom-hint">Voir en grand</span></a>{carte}
      </div>""" if image else ""
    solo = "" if image else " hero-grid-solo"
    return f"""  <section class="hero">
    <div class="container hero-grid{solo}">
      <div class="hero-text">
        <span class="eyebrow">{eyebrow}</span>
        <h1>{h1_html(h1)}</h1>
        <p class="lead">{lead}</p>
        {rappel_form(clair=True) if rappel else f'''<div class="cta-row">
          <a href="/contact" class="btn btn-primary">Demander un devis gratuit</a>
          <a href="tel:{PHONE_TEL}" class="btn btn-outline">Appeler le {PHONE}</a>
        </div>'''}
        <ul class="hero-reassurance">
{items}
        </ul>
      </div>{media}
    </div>
  </section>"""


def paragraphs(ps, style=""):
    return "\n".join(f"        <p{style}>{p}</p>" for p in ps)


def zone_url(slug):
    return f"/nettoyage-{slug}"


# ------------------------------------------------------------ page département
def departement_page(d):
    path = zone_url(d["slug"])
    crumbs = [("Accueil", "/"), ("Zones d'intervention", P_ZONES), (d["nom"], path)]

    buildings = "\n".join(f"""        <div class="building-card">
          <h3>{t}</h3>
          <p>{txt}</p>
        </div>""" for t, txt in d["batiments"])

    villes = "\n".join(f"""        <a class="city-card" href="{zone_url(v['slug'])}">
          <span class="dept">{v['badge']}</span>
          <h3>{v['carte_titre']}</h3>
          <p>{v['carte_texte']}</p>
        </a>""" for v in d["villes"])

    autres = ", ".join(d["autres_communes"])
    if d["villes"]:
        villes_section = f"""  <section class="section-tint">
    <div class="container">
      {section_head("Nos villes", d['villes_titre'], d['villes_intro'])}
      <div class="city-grid{' cols-4' if len(d['villes']) == 4 else ''}">
{villes}
      </div>
      <div class="cross-link-box">
        <p><strong>Autres communes desservies {d['dans']} :</strong> {autres}. {d['autres_note']}</p>
      </div>
    </div>
  </section>"""
    else:
        chips = "\n".join(f"          <span>{c}</span>" for c in d["autres_communes"])
        villes_section = f"""  <section>
    <div class="container">
      <div class="zone-box">
        <h2>{d['villes_titre']}</h2>
        <p>{d['villes_intro']}</p>
        <div class="city-tags">
{chips}
        </div>
        <p style="margin-top:22px;">{d['autres_note']}</p>
      </div>
    </div>
  </section>"""

    body = f"""{breadcrumb_html(crumbs)}
{hero(d['eyebrow'], d['h1'], d['lead'], reassurance_locale(d['reassurance']), alt=d['alt'], path=path)}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">{d['presence_eyebrow']}</span>
        <h2>{d['presence_titre']}</h2>
{paragraphs(d['presence'][:1])}
      </div>
      <div>
        {check_list(d['presence_points'][:3])}
      </div>
    </div>
  </section>

{ai_box(f"Particuliers {d['dans']} : vous ne payez que la moitié", COURT, etapes=False, alt=False)}

  <section>
    <div class="container">
      {section_head("Sur le terrain", d['batiments_titre'], d['batiments_intro'])}
      <div class="building-grid">
{buildings}
      </div>
    </div>
  </section>


{villes_section}

{faq_block(d['faq'][:3], title=d['faq_titre'], tint=False)}

{cta_final(d['cta_titre'], d['cta_texte'])}
"""
    schemas = [
        business_schema([d["nom"]] + [v["nom"] for v in d["villes"]]),
        service_schema(d["h1"], d["nom"]),
        breadcrumb_schema(crumbs),
        faq_schema(d["faq"][:3]),
    ]
    write(path, page(path, d["title"], d["description"], body, schemas))


# ------------------------------------------------------------ page ville
def ville_page(v):
    path = zone_url(v["slug"])
    dpath = zone_url(v["dept_slug"])
    crumbs = [("Accueil", "/"), (v["dept_nom"], dpath), (v["nom"], path)]

    exemples = "\n".join(f"""        <article class="service-card">
          <span class="icon-wrap">{icon(ic)}</span>
          <h3>{t}</h3>
          <p>{txt}</p>
        </article>""" for ic, t, txt in v["exemples"][:3])

    secteurs = "\n".join(f"          <span>{s}</span>" for s in v["secteurs"])
    voisines = "\n".join(f"          <span>{s}</span>" for s in v["voisines"])
    liens = "".join(f' <a href="{zone_url(slug)}" class="btn btn-outline" style="color:#fff;background:transparent;border-color:rgba(255,255,255,.4);margin-left:8px;">{label}</a>' for label, slug in v.get("liens", []))

    body = f"""{breadcrumb_html(crumbs)}
{hero(v['eyebrow'], v['h1'], v['lead'], reassurance_locale(v['reassurance']), alt=v['alt'], path=path)}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">{v['contexte_eyebrow']}</span>
        <h2>{v['contexte_titre']}</h2>
{paragraphs(v['contexte'][:1])}
      </div>
      <div>
        <h3 style="margin-bottom:16px;">{v['situations_titre']}</h3>
        {check_list(v['situations'][:3])}
      </div>
    </div>
  </section>

{ai_box(f"Particuliers à {v['nom']} : vous ne payez que la moitié", COURT, etapes=False, alt=False)}

  <section>
    <div class="container">
      {section_head("Exemples de prestations", v['exemples_titre'], v['exemples_intro'])}
      <div class="services-grid">
{exemples}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      <div class="zone-box">
        <h2>{v['secteurs_titre']}</h2>
        <p>{v['secteurs_texte']}</p>
        <div class="city-tags featured">
{secteurs}
        </div>
        <p style="margin-top:22px;">{v['voisines_texte']}</p>
        <div class="city-tags">
{voisines}
        </div>
        <p style="margin-top:22px;"><a href="{dpath}" class="btn btn-light">Nettoyage {v['dept_dans']}</a>{liens}</p>
      </div>
    </div>
  </section>


{faq_block(v['faq'][:3], title=v['faq_titre'])}

{cta_final(v['cta_titre'], v['cta_texte'])}
"""
    schemas = [
        business_schema([v["nom"], v["dept_nom"]]),
        service_schema(v["h1"], v["nom"]),
        breadcrumb_schema(crumbs),
        faq_schema(v["faq"][:3]),
    ]
    write(path, page(path, v["title"], v["description"], body, schemas))


if __name__ == "__main__":
    for d in content_departements.DEPARTEMENTS:
        departement_page(d)
    for v in content_villes.VILLES:
        ville_page(v)
    import pages
    pages.all_pages()
    # GitHub Pages : domaine personnalisé et pas de traitement Jekyll
    with open(os.path.join(OUT, "CNAME"), "w") as f:
        f.write("balayo.fr\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
