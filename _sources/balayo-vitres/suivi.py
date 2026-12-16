"""Suivi des conversions Google Ads (avec bandeau de consentement).

Tant que GADS_ID est vide, rien n'est ajouté au site : pas de balise, pas de bandeau.
Pour activer : renseigner l'ID (« AW-... ») et les libellés fournis par Google Ads,
puis relancer python3 build.py.
"""
import json

GADS_ID = "AW-18470076142"          # ex. "AW-123456789"
LIBELLES = {
    "form": "eUhhCIu0xMwdEO79m-dE",       # conversion « Vitres – Formulaire devis »
    "tel": "zftFCLerxcwdEO79m-dE",        # conversion « Vitres – Clic téléphone »
    "wa": "-bnUCKbcvcwdEO79m-dE",         # conversion « Vitres – Clic WhatsApp » (facultatif)
}
# Microsoft Clarity (enregistrements de visites), chargé seulement après « Accepter ».
CLARITY_ID = "zu6vanc374"                         # ex. "abcd1234ef" (identifiant du projet Clarity)

ACTIF = bool(GADS_ID)


def head():
    """Balise Google chargée seulement après accord du visiteur (consentement CNIL)."""
    if not ACTIF:
        return ""
    cfg = json.dumps({"id": GADS_ID, "l": {k: v for k, v in LIBELLES.items() if v}, "cl": CLARITY_ID})
    return f"""
<script>
(function () {{
  var C = {cfg};
  window.dataLayer = window.dataLayer || [];
  function gtag() {{ dataLayer.push(arguments); }}
  var charge = false;
  function accord() {{ try {{ return localStorage.getItem('balayo-consent') === 'granted'; }} catch (e) {{ return false; }} }}
  window.balayoActiverSuivi = function () {{
    if (charge || !accord()) return;
    charge = true;
    gtag('js', new Date());
    gtag('config', C.id);
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + C.id;
    document.head.appendChild(s);
    if (C.cl) {{
      window.clarity = window.clarity || function () {{ (window.clarity.q = window.clarity.q || []).push(arguments); }};
      var m = document.createElement('script');
      m.async = true; m.src = 'https://www.clarity.ms/tag/' + C.cl;
      document.head.appendChild(m);
      window.clarity('consent');
    }}
  }};
  window.balayoConv = function (k) {{
    if (!accord() || !C.l[k]) return;
    window.balayoActiverSuivi();
    gtag('event', 'conversion', {{ send_to: C.id + '/' + C.l[k] }});
  }};
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a[href^="tel:"], a[href*="wa.me/"]');
    if (a) window.balayoConv(a.getAttribute('href').indexOf('tel:') === 0 ? 'tel' : 'wa');
  }}, true);
  window.balayoActiverSuivi();
}})();
</script>"""


def bandeau():
    if not ACTIF:
        return ""
    return """
<div class="cookie-banner" id="cookie-banner" role="dialog" aria-live="polite" aria-label="Cookies" hidden>
  <p>""" + ("Nous utilisons des cookies de mesure (Google Ads et Microsoft Clarity) pour savoir si nos annonces vous ont amené ici et comment le site est utilisé. Ils ne sont déposés qu'avec votre accord." if CLARITY_ID else "Nous utilisons un cookie de mesure Google Ads pour savoir si nos annonces vous ont amené ici. Il n'est déposé qu'avec votre accord.") + """ <a href="/politique-de-confidentialite#cookies">En savoir plus</a></p>
  <div class="cookie-actions">
    <button type="button" class="btn btn-outline" data-consent="denied">Refuser</button>
    <button type="button" class="btn btn-outline" data-consent="granted">Accepter</button>
  </div>
</div>
<script>
(function () {
  var b = document.getElementById('cookie-banner');
  var choix = null; try { choix = localStorage.getItem('balayo-consent'); } catch (e) {}
  if (!choix) b.hidden = false;
  b.addEventListener('click', function (e) {
    var v = e.target.getAttribute('data-consent'); if (!v) return;
    try { localStorage.setItem('balayo-consent', v); } catch (err) {}
    b.hidden = true;
    if (v === 'granted' && window.balayoActiverSuivi) window.balayoActiverSuivi();
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('[data-gerer-cookies]')) { e.preventDefault(); b.hidden = false; }
  });
})();
</script>"""


def lien_footer():
    return '\n        <a href="#" data-gerer-cookies>Gérer les cookies</a>' if ACTIF else ""


def texte_confidentialite():
    if not ACTIF:
        return """      <h2 id="cookies">Cookies</h2>
      <p>Ce site utilise uniquement des cookies techniques, nécessaires à son bon fonctionnement (affichage des pages, police de caractères, envoi du formulaire). Ces cookies ne nécessitent pas votre consentement.</p>
      <p>Si des outils de mesure d'audience ou de publicité venaient à être ajoutés, ils ne seraient activés qu'après recueil de votre consentement, via un bandeau vous permettant de les accepter ou de les refuser. Cette page serait alors mise à jour.</p>"""
    return """      <h2 id="cookies">Cookies</h2>
      <p>Ce site utilise des cookies techniques, nécessaires à son bon fonctionnement (affichage des pages, police de caractères, envoi du formulaire), qui ne nécessitent pas votre consentement.</p>
      <p>Avec votre accord uniquement, nous utilisons aussi la balise Google Ads (Google Ireland Limited) pour mesurer l'efficacité de nos annonces : elle indique si une visite venue d'une annonce a donné lieu à une demande de devis, à un appel ou à un message WhatsApp. Elle ne nous transmet ni votre nom ni vos coordonnées. Ce cookie est conservé 13 mois au maximum.</p>""" + ("""
      <p>Avec votre accord uniquement, nous utilisons aussi Microsoft Clarity (Microsoft Ireland Operations Limited) pour comprendre comment le site est utilisé : pages consultées, défilement, clics, sous forme de statistiques et d'enregistrements anonymes de navigation. Les textes saisis dans les formulaires sont masqués et ne sont jamais enregistrés. Ces cookies sont conservés 13 mois au maximum.</p>""" if CLARITY_ID else "") + """
      <p>Votre choix (accepter ou refuser) est mémorisé dans votre navigateur. Vous pouvez le modifier à tout moment avec le lien « Gérer les cookies » en bas de chaque page. Refuser n'a aucune conséquence sur l'utilisation du site.</p>"""
