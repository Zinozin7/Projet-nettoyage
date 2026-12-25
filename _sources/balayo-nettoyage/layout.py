"""Gabarit commun (en-tête, pied de page, SEO) du site de nettoyage généraliste Balayo."""
import json

import suivi

# Domaine : balayo.fr (transféré chez OVH le 20 déc. 2026). Pour changer : ici + CNAME dans build.py.
SITE = "https://balayo.fr"
SITE_VITRES = "https://nettoyage-vitres-idf.fr"
BRAND = "Balayo"
PHONE = "07 86 43 80 05"
PHONE_TEL = "0786438005"
PHONE_INTL = "+33786438005"
EMAIL = "contact.balayo@gmail.com"
LASTMOD = "2026-12-19"

ICONS = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "check": '<circle cx="12" cy="12" r="10"/><path d="M9 12l2 2 4-4"/>',
    "alert": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "tag": '<path d="M20.59 13.41L11 3.83V3H3v8h.83l9.58 9.59a2 2 0 0 0 2.83 0l4.35-4.35a2 2 0 0 0 0-2.83z"/><circle cx="6.5" cy="6.5" r="1.5"/>',
    "home": '<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
    "window": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 12h18"/><path d="M12 3v18"/>',
    "bay": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M12 4v16"/><path d="M9 11v2M15 11v2"/>',
    "veranda": '<path d="M3 21V10l9-6 9 6v11"/><path d="M3 21h18"/><path d="M8 21v-9M12 21V8M16 21v-9"/>',
    "roof": '<path d="M2 20L12 4l10 16z"/><rect x="9" y="11" width="6" height="5"/>',
    "shop": '<path d="M3 9l1.5-5h15L21 9"/><path d="M4 9v11h16V9"/><path d="M3 9h18"/><path d="M9 20v-6h6v6"/>',
    "office": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87L18.18 21 12 17.77 5.82 21 7 14.14l-5-4.87 6.91-1.01L12 2z"/>',
    "drop": '<path d="M12 2s7 7.58 7 12a7 7 0 1 1-14 0c0-4.42 7-12 7-12z"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "sparkle": '<path d="M12 2l1.5 5.5L19 9l-5.5 1.5L12 16l-1.5-5.5L5 9l5.5-1.5z"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    "arrow": '<path d="M5 12h14"/><path d="M12 5l7 7-7 7"/>',
    "chevron": '<path d="M6 9l6 6 6-6"/>',
    "menu": '<path d="M3 12h18M3 6h18M3 18h18"/>',
    "close": '<path d="M18 6L6 18M6 6l12 12"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "broom": '<path d="M19 3l-7.5 7.5"/><path d="M9.5 9.5l5 5"/><path d="M14.5 14.5L9 21H3l2.5-6.5L9.5 9.5"/><path d="M6 17l2 2"/>',
    "flame": '<path d="M12 22c4 0 7-3 7-7 0-5-4-7-5-12-2 3-3 5-3 7-1-1-2-2-2-4-2 2-4 5-4 9 0 4 3 7 7 7z"/>',
    "box": '<path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8"/><path d="M12 13v8"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3L21 2M17 6l3 3M15 8l2 2"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6"/>',
    "building": '<rect x="4" y="2" width="16" height="20" rx="1"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
}

WHATSAPP_PATH = '<path d="M17.472 14.382c-.297-.149-1.758-.868-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.299-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413"/>'


def icon(name, filled=False):
    style = ' style="fill:currentColor;stroke:none;"' if filled else ""
    return f'<svg class="icon" viewBox="0 0 24 24"{style}>{ICONS[name]}</svg>'


def check_list(items, kind="check", extra_class=""):
    cls = f' class="check-list {extra_class}"' if extra_class else ' class="check-list"'
    lis = "\n".join(f"          <li>{icon(kind)}{t}</li>" for t in items)
    return f"<ul{cls}>\n{lis}\n        </ul>"


def section_head(eyebrow, title, lead=None, center=True):
    c = " center" if center else ""
    lead_html = f'\n        <p class="lead">{lead}</p>' if lead else ""
    return f"""<div class="section-head{c}">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{title}</h2>{lead_html}
      </div>"""


def faq_block(items, title="Questions fréquentes", eyebrow="FAQ", tint=True):
    rows = []
    for q, a in items:
        rows.append(f"""        <div class="faq-item">
          <button class="faq-question" aria-expanded="false">
            {q}
            {icon("plus")}
          </button>
          <div class="faq-answer"><p>{a}</p></div>
        </div>""")
    cls = ' class="section-tint"' if tint else ""
    return f"""  <section{cls}>
    <div class="container">
      {section_head(eyebrow, title)}
      <div class="faq-list">
{chr(10).join(rows)}
      </div>
    </div>
  </section>"""


def faq_schema(items):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": strip(q),
             "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
            for q, a in items
        ],
    }


RAPPEL_JS = """<script>
document.addEventListener('DOMContentLoaded', function () {
  if (window.__rappel || !window.fetch) return; window.__rappel = true;
  document.querySelectorAll('.rappel-form').forEach(function (form) {
    var tel = form.querySelector('input[name=telephone]'), err = form.querySelector('.form-hint');
    var ok = form.parentNode.querySelector('.rappel-ok'), ko = form.parentNode.querySelector('.rappel-ko');
    function telOk() { return tel.value.replace(/[^0-9]/g, '').length >= 9; }
    tel.addEventListener('input', function () { if (telOk()) { err.hidden = true; tel.removeAttribute('aria-invalid'); } });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!telOk()) { err.hidden = false; tel.setAttribute('aria-invalid', 'true'); tel.focus(); return; }
      form.querySelector('input[name=page]').value = location.pathname;
      var data = new FormData(form), btn = form.querySelector('button');
      btn.disabled = true; form.hidden = true; ok.hidden = false;
      fetch(form.action, { method: 'POST', headers: {'Accept': 'application/json'}, body: data, keepalive: true })
        .then(function (r) { return r.json(); }).then(function (d) {
          if (d.success !== true) throw new Error('envoi');
          if (window.balayoConv) window.balayoConv('form');
        }).catch(function () { ok.hidden = true; ko.hidden = false; form.hidden = false; btn.disabled = false; });
    });
  });
});
</script>"""


def rappel_form(clair=False):
    """Formulaire court « On vous rappelle » : nom, téléphone, commune."""
    return f"""<div class="rappel{' rappel-clair' if clair else ''}">
          <form class="rappel-form" action="https://api.web3forms.com/submit" method="POST">
            <input type="hidden" name="access_key" value="077a16c6-12c8-4e26-9a6e-1c032449a65b">
            <input type="hidden" name="subject" value="Demande de rappel - Balayo Nettoyage">
            <input type="hidden" name="from_name" value="Site Balayo Nettoyage">
            <input type="hidden" name="page" value="">
            <input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
            <label><span>Votre nom</span><input type="text" name="nom" autocomplete="name" required></label>
            <label><span>Votre téléphone</span><input type="tel" name="telephone" autocomplete="tel" inputmode="tel" required></label>
            <label><span>Votre commune</span><input type="text" name="commune" autocomplete="address-level2" required></label>
            <button type="submit" class="btn {'btn-primary' if clair else 'btn-light'}">Être rappelé gratuitement</button>
            <small class="form-hint" hidden>Indiquez un numéro de téléphone valide.</small>
          </form>
          <p class="rappel-ok" hidden>Merci ! Nous vous rappelons très rapidement.</p>
          <p class="rappel-ko" hidden>L'envoi n'a pas abouti. Réessayez ou appelez le <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
          <p class="rappel-note">Vos coordonnées restent confidentielles · Sans engagement · Appel non surtaxé</p>
          <p class="rappel-note">Tous les jours, 8h–20h : <a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="/contact">devis détaillé</a></p>
        </div>
{RAPPEL_JS}"""


def cta_final(title, text="Laissez votre nom et votre numéro : nous vous rappelons pour un devis gratuit, sans obligation."):
    # Les anciens textes « Indiquez la surface… » ne collent plus à un formulaire en 3 cases.
    if text.startswith(("Indiquez", "Décrivez")):
        text = "Laissez votre nom et votre numéro : nous vous rappelons pour un devis gratuit, sans obligation."
    return f"""  <section>
    <div class="container">
      <div class="cta-final">
        <h2>{title}</h2>
        <p>{text}</p>
        {rappel_form()}
      </div>
    </div>
  </section>"""


def steps_block(steps, eyebrow="Notre méthode", title="Comment se déroule l'intervention", tint=False):
    cards = "\n".join(f"""        <div class="step-card">
          <span class="step-number">{i}</span>
          <h3>{t}</h3>
          <p>{d}</p>
        </div>""" for i, (t, d) in enumerate(steps, 1))
    cls = ' class="section-tint"' if tint else ""
    return f"""  <section{cls}>
    <div class="container">
      {section_head(eyebrow, title)}
      <div class="steps-grid">
{cards}
      </div>
    </div>
  </section>"""


def breadcrumb_html(crumbs):
    parts = []
    for i, (label, url) in enumerate(crumbs):
        if i:
            parts.append('<span class="sep">/</span>')
        parts.append(f'<a href="{url}">{label}</a>' if url and i < len(crumbs) - 1 else f"<span>{label}</span>")
    return f"""  <div class="container">
    <nav class="breadcrumb" aria-label="Fil d'Ariane">
      {chr(10).join("      " + p if j else p for j, p in enumerate(parts))}
    </nav>
  </div>
"""


def breadcrumb_schema(crumbs):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": label,
             "item": SITE + (url if url != "/" else "/")}
            for i, (label, url) in enumerate(crumbs, 1)
        ],
    }


def business_schema(area=None):
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": SITE + "/#entreprise",
        "name": BRAND,
        "description": "Entreprise de nettoyage et de ménage pour particuliers et professionnels en Île-de-France.",
        "telephone": PHONE_INTL,
        "url": SITE,
        "image": SITE + "/assets/img/photos/hero-accueil.jpg",
        "logo": SITE + "/assets/img/logo-balayo.jpg",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "28 Avenue de la Victoire",
            "postalCode": "77400",
            "addressLocality": "Lagny-sur-Marne",
            "addressRegion": "Île-de-France",
            "addressCountry": "FR",
        },
        "areaServed": area or ["Île-de-France"],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
            "opens": "08:00", "closes": "20:00",
        }],
    }


def service_schema(name, area):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "serviceType": "Nettoyage et ménage",
        "areaServed": area,
        # Fournisseur complet (adresse comprise) : un LocalBusiness sans adresse est une erreur pour Google.
        "provider": {k: v for k, v in business_schema().items() if k not in ("@context", "areaServed", "description", "openingHoursSpecification")},
    }


# ---------------------------------------------------------------- navigation
# Menu volontairement court : 5 rubriques + devis + téléphone.
P_PART = "/menage-a-domicile"
P_PRO = "/nettoyage-professionnels"
P_AI = "/avance-immediate"
P_ZONES = "/zones-d-intervention"

NAV = [
    ("Particuliers", P_PART),
    ("Professionnels", P_PRO),
    ("Avance immédiate", P_AI),
    ("Zones", P_ZONES),
    ("Contact", "/contact"),
]

NAV_ZONES = [
    ("Paris (75)", "/nettoyage-paris"),
    ("Seine-et-Marne (77)", "/nettoyage-seine-et-marne"),
    ("Yvelines (78)", "/nettoyage-yvelines"),
    ("Essonne (91)", "/nettoyage-essonne"),
    ("Hauts-de-Seine (92)", "/nettoyage-hauts-de-seine"),
    ("Seine-Saint-Denis (93)", "/nettoyage-seine-saint-denis"),
    ("Val-de-Marne (94)", "/nettoyage-val-de-marne"),
    ("Val-d'Oise (95)", "/nettoyage-val-d-oise"),
]

SERVICES_PART = [
    ("Ménage à domicile", P_PART),
    ("Nettoyage d'appartement", "/nettoyage-appartement"),
    ("Remise en état avant état des lieux", "/remise-en-etat-logement"),
    ("Nettoyage après dégât des eaux", "/nettoyage-apres-degat-des-eaux"),
    ("Nettoyage après incendie", "/nettoyage-apres-incendie"),
    ("Nettoyage Diogène", "/nettoyage-diogene"),
    ("Nettoyage de terrasse", "/nettoyage-terrasse"),
]
SERVICES_PRO = [
    ("Nettoyage de bureaux et locaux", P_PRO),
    ("Entretien de locaux professionnels", "/entretien-de-locaux-professionnels"),
    ("Nettoyage de fin de chantier", "/nettoyage-de-fin-de-chantier"),
]

LOGO = '<img src="/assets/img/logo-balayo.jpg" alt="" width="42" height="42"><span class="logo-name">Balayo<span>Nettoyage</span></span>'


def header():
    links = "\n".join(
        f'        <li><a href="{u}" class="nav-link{" nav-ai" if u == P_AI else ""}">{l}</a></li>' for l, u in NAV)
    mob = "\n".join(f'    <a href="{u}">{l}</a>' for l, u in NAV)
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a href="/" class="logo" aria-label="Balayo, accueil">{LOGO}</a>

    <nav class="main-nav" aria-label="Navigation principale">
      <ul>
{links}
      </ul>
    </nav>

    <div class="header-actions">
      <a href="tel:{PHONE_TEL}" class="header-phone">
        {icon("phone")}
        <span class="header-phone-text">{PHONE}</span>
      </a>
      <a href="/contact" class="btn btn-primary">Devis gratuit</a>
      <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false">
        {icon("menu")}
      </button>
    </div>
  </div>
</header>

<div class="mobile-menu" aria-label="Menu mobile">
  <div class="mobile-menu-header">
    <a href="/" class="logo">{LOGO}</a>
    <button class="mobile-menu-close" aria-label="Fermer le menu">
      {icon("close")}
    </button>
  </div>
  <div class="mobile-menu-body">
    <a href="/">Accueil</a>
{mob}
    <a href="tel:{PHONE_TEL}">{PHONE}</a>
    <a href="/contact" class="btn btn-primary">Devis gratuit</a>
  </div>
</div>
"""


def footer():
    li = lambda items: "\n".join(f'          <li><a href="{u}">{l}</a></li>' for l, u in items)
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid footer-grid-4">
      <div class="footer-brand">
        <a href="/" class="logo">Balayo&nbsp;<span>Nettoyage</span></a>
        <p>Entreprise de nettoyage et de ménage pour les particuliers et les professionnels, dans toute l'Île-de-France.</p>
        <p style="margin-top:14px;">Pour vos vitres : <a href="{SITE_VITRES}/" class="text-link">Balayo Vitres</a>.</p>
      </div>
      <div>
        <h4>Particuliers</h4>
        <ul>
{li(SERVICES_PART)}
          <li><a href="{P_AI}">L'avance immédiate expliquée</a></li>
        </ul>
      </div>
      <div>
        <h4>Professionnels</h4>
        <ul>
{li(SERVICES_PRO)}
        </ul>
        <h4 style="margin-top:22px;">Zones</h4>
        <ul>
{li(NAV_ZONES)}
          <li><a href="{P_ZONES}">Toutes nos zones</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul class="footer-contact">
          <li>{icon("phone")}<a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>{icon("pin")}<span>Île-de-France</span></li>
          <li>{icon("clock")}<span>Tous les jours, 8h–20h</span></li>
        </ul>
        <a href="/contact" class="btn btn-outline" style="margin-top:16px;">Demander un devis</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span id="year"></span> Balayo — Tous droits réservés.</span>
      <div style="display:flex;gap:18px;flex-wrap:wrap;">
        <a href="/mentions-legales">Mentions légales</a>
        <a href="/politique-de-confidentialite">Politique de confidentialité</a>{suivi.lien_footer()}
      </div>
    </div>
  </div>
</footer>

<a href="tel:{PHONE_TEL}" class="floating-call">
  <svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{ICONS["phone"]}</svg>
  {PHONE}
</a>

<a href="https://wa.me/33786438005?text=Bonjour%20Balayo%2C%20je%20souhaite%20un%20devis%20pour%20un%20nettoyage." class="floating-whatsapp" target="_blank" rel="noopener" aria-label="Contacter Balayo sur WhatsApp">
  <svg class="icon" viewBox="0 0 24 24">{WHATSAPP_PATH}</svg>
</a>

<script>document.getElementById('year').textContent = new Date().getFullYear();</script>
<script src="/assets/js/main.js"></script>{suivi.bandeau()}
"""


def page(path, title, description, body, schemas=(), og_desc=None, noindex=False, extra_head=""):
    url = SITE + (path if path != "/" else "/")
    blocks = "\n".join(
        '<script type="application/ld+json">\n' + json.dumps(s, ensure_ascii=False, indent=2) + "\n</script>"
        for s in schemas
    )
    robots = '\n<meta name="robots" content="noindex">' if noindex else ""
    canonical = "" if noindex else f'\n<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">{canonical}{robots}

<meta property="og:type" content="website">
<meta property="og:site_name" content="Balayo">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{og_desc or description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/photos/hero-accueil.jpg">
<meta property="og:locale" content="fr_FR">
<meta name="theme-color" content="#0d2a52">
<meta name="claude:search" content="Site d'une entreprise de nettoyage et de ménage en Île-de-France : pages particuliers, professionnels, avance immédiate du crédit d'impôt, zones d'intervention et demande de devis.">

<link rel="icon" href="/assets/img/logo-balayo.jpg" type="image/jpeg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
{blocks}{extra_head}{suivi.head()}
</head>
<body>

{header()}
<main>

{body}

</main>

{footer()}</body>
</html>
"""
