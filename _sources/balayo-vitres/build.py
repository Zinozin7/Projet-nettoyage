"""Génère les pages du site balayo-vitres.fr dans ../../balayo-vitres/.

Usage : python3 build.py
Les textes de chaque département et de chaque ville sont dans content_*.py.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from layout import (  # noqa: E402
    PHONE, PHONE_TEL, icon, check_list, section_head, faq_block, faq_schema,
    cta_final, breadcrumb_html, breadcrumb_schema, business_schema, service_schema, page,
)
from visuels import visuel  # noqa: E402
import content_departements  # noqa: E402
import content_villes  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "balayo-vitres")


def write(path, html):
    folder = os.path.join(OUT, path.strip("/"))
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("écrit :", path)


def h1_html(h1):
    """Met en gras la partie locale du titre : « Nettoyage de vitres <b>à Lagny</b> »."""
    m = re.match(r"(Nettoyage de vitres(?: pour les \w+)?)\s+(.*)", h1)
    return f"{m.group(1)} <b>{m.group(2)}</b>" if m else h1


GLASS = ("Particuliers &amp; professionnels", "Fenêtres, baies, vitrines"), ("Intervention en Île-de-France", "Les 8 départements")


def hero(eyebrow, h1, lead, reassurance, image=True, alt="", glass=GLASS, path=None):
    src, w, h, alt, large = visuel(path, alt)
    carte = "" if large else f'\n        <div class="glass-card"><span><strong>{glass[0][0]}</strong>{glass[0][1]}</span><span><strong>{glass[1][0]}</strong>{glass[1][1]}</span></div>'
    items = "\n".join(f"          <li>{icon(i)}{t}</li>" for i, t in reassurance)
    media = f"""
      <div class="hero-media{' is-wide' if large else ''}">
        <img src="{src}" alt="{alt}" width="{w}" height="{h}" fetchpriority="high">{carte}
      </div>""" if image else ""
    solo = "" if image else " hero-grid-solo"
    return f"""  <section class="hero">
    <div class="container hero-grid{solo}">
      <div class="hero-text">
        <span class="eyebrow">{eyebrow}</span>
        <h1>{h1_html(h1)}</h1>
        <p class="lead">{lead}</p>
        <div class="cta-row">
          <a href="/contact" class="btn btn-primary">Demander un devis gratuit</a>
          <a href="tel:{PHONE_TEL}" class="btn btn-outline">Appeler le {PHONE}</a>
        </div>
        <ul class="hero-reassurance">
{items}
        </ul>
      </div>{media}
    </div>
  </section>"""


def paragraphs(ps, style=""):
    return "\n".join(f"        <p{style}>{p}</p>" for p in ps)


AUDIENCE_DEFAUT = ("Vos fenêtres, baies vitrées et vérandas", "Vos vitrines, bureaux et parties communes",
                   "Nettoyage de vitres pour particuliers", "Nettoyage de vitres pour professionnels")


def audience_block(title, part_text, part_points, pro_text, pro_points, eyebrow="Particuliers et professionnels", libelles=AUDIENCE_DEFAUT):
    h_part, h_pro, b_part, b_pro = libelles
    return f"""  <section>
    <div class="container">
      {section_head(eyebrow, title)}
      <div class="audience-grid">
        <div class="audience-card">
          <span class="eyebrow">Particuliers</span>
          <h3>{h_part}</h3>
          <p>{part_text}</p>
          {check_list(part_points)}
          <a href="/nettoyage-vitres-particuliers" class="btn btn-primary">{b_part}</a>
        </div>
        <div class="audience-card is-pro">
          <span class="eyebrow">Professionnels</span>
          <h3>{h_pro}</h3>
          <p>{pro_text}</p>
          {check_list(pro_points)}
          <a href="/nettoyage-vitres-professionnels" class="btn btn-light">{b_pro}</a>
        </div>
      </div>
    </div>
  </section>"""


# ------------------------------------------------------------ page département
def departement_page(d):
    path = f"/nettoyage-vitres-{d['slug']}"
    crumbs = [("Accueil", "/"), ("Zones d'intervention", "/zones-d-intervention"), (d["nom"], path)]

    buildings = "\n".join(f"""        <div class="building-card">
          <h3>{t}</h3>
          <p>{txt}</p>
        </div>""" for t, txt in d["batiments"])

    villes = "\n".join(f"""        <a class="city-card" href="/nettoyage-vitres-{v['slug']}">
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
{hero(d['eyebrow'], d['h1'], d['lead'], d['reassurance'], alt=d['alt'], path=path)}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">{d['presence_eyebrow']}</span>
        <h2>{d['presence_titre']}</h2>
{paragraphs(d['presence'])}
      </div>
      <div>
        {check_list(d['presence_points'])}
      </div>
    </div>
  </section>

  <section>
    <div class="container">
      {section_head("Sur le terrain", d['batiments_titre'], d['batiments_intro'])}
      <div class="building-grid">
{buildings}
      </div>
    </div>
  </section>

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">Accès et organisation</span>
        <h2>{d['acces_titre']}</h2>
{paragraphs(d['acces'])}
      </div>
      <div>
        {check_list(d['acces_points'], kind="sparkle", extra_class="issue-list")}
      </div>
    </div>
  </section>

{audience_block(d['public_titre'], *d['public'])}

{villes_section}

{faq_block(d['faq'], title=d['faq_titre'], tint=False)}

{cta_final(d['cta_titre'], d['cta_texte'])}
"""
    schemas = [
        business_schema([d["nom"]] + [v["nom"] for v in d["villes"]]),
        service_schema(d["h1"], d["nom"]),
        breadcrumb_schema(crumbs),
        faq_schema(d["faq"]),
    ]
    write(path, page(path, d["title"], d["description"], body, schemas))


# ------------------------------------------------------------ page ville
def ville_page(v):
    path = f"/nettoyage-vitres-{v['slug']}"
    dpath = f"/nettoyage-vitres-{v['dept_slug']}"
    crumbs = [("Accueil", "/"), (v["dept_nom"], dpath), (v["nom"], path)]

    exemples = "\n".join(f"""        <article class="service-card">
          <span class="icon-wrap">{icon(ic)}</span>
          <h3>{t}</h3>
          <p>{txt}</p>
        </article>""" for ic, t, txt in v["exemples"])

    secteurs = "\n".join(f"          <span>{s}</span>" for s in v["secteurs"])
    voisines = "\n".join(f"          <span>{s}</span>" for s in v["voisines"])
    liens = "".join(f' <a href="/nettoyage-vitres-{slug}" class="btn btn-outline" style="color:#fff;background:transparent;border-color:rgba(255,255,255,.4);margin-left:8px;">{label}</a>' for label, slug in v.get("liens", []))

    body = f"""{breadcrumb_html(crumbs)}
{hero(v['eyebrow'], v['h1'], v['lead'], v['reassurance'], alt=v['alt'], path=path)}

  <section class="section-tint">
    <div class="container split">
      <div>
        <span class="eyebrow">{v['contexte_eyebrow']}</span>
        <h2>{v['contexte_titre']}</h2>
{paragraphs(v['contexte'])}
      </div>
      <div>
        <h3 style="margin-bottom:16px;">{v['situations_titre']}</h3>
        {check_list(v['situations'])}
      </div>
    </div>
  </section>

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
        <p style="margin-top:22px;"><a href="{dpath}" class="btn btn-light">Nettoyage de vitres {v['dept_dans']}</a>{liens}</p>
      </div>
    </div>
  </section>

{audience_block(v['public_titre'], *v['public'], libelles=v['public_libelles'])}

{faq_block(v['faq'], title=v['faq_titre'])}

{cta_final(v['cta_titre'], v['cta_texte'])}
"""
    schemas = [
        business_schema([v["nom"], v["dept_nom"]]),
        service_schema(v["h1"], v["nom"]),
        breadcrumb_schema(crumbs),
        faq_schema(v["faq"]),
    ]
    write(path, page(path, v["title"], v["description"], body, schemas))


if __name__ == "__main__":
    for d in content_departements.DEPARTEMENTS:
        departement_page(d)
    for v in content_villes.VILLES:
        ville_page(v)
    import pages
    pages.all_pages()
