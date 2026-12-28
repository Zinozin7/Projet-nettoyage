"""Suivi des conversions Google Ads (avec bandeau de consentement).

Tant que GADS_ID est vide, rien n'est ajouté au site : pas de balise, pas de bandeau.
Pour activer : renseigner l'ID (« AW-... ») et les libellés fournis par Google Ads,
puis relancer python3 build.py.
"""
import json

GADS_ID = "AW-18470076142"   # même compte Google Ads que le site vitres
LIBELLES = {
    "form": "eUhhCIu0xMwdEO79m-dE",
    "tel": "zftFCLerxcwdEO79m-dE",
    "wa": "-bnUCKbcvcwdEO79m-dE",
}
# Microsoft Clarity (enregistrements de visites), chargé seulement après « Accepter ».
CLARITY_ID = "zxjq1je496"                   # projet Clarity dédié au nettoyage (séparé du site vitres)
# GoatCounter : statistiques de visites sans cookie (exemptées de consentement, CNIL).
GOAT = "balayo-nettoyage"                       # code du compteur GoatCounter dédié au nettoyage (séparé du site vitres)

ACTIF = bool(GADS_ID)


def head():
    """Balise Google chargée seulement après accord du visiteur (consentement CNIL)."""
    if not ACTIF:
        return ""
    cfg = json.dumps({"id": GADS_ID, "l": {k: v for k, v in LIBELLES.items() if v}, "cl": CLARITY_ID})
    goat = (f'\n<script data-goatcounter="https://{GOAT}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if GOAT else "")
    return goat + f"""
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
    // Mode consentement de Google (signaux exigés pour les visiteurs européens) :
    // la balise n'est chargée qu'après « Accepter », on transmet donc l'accord donné.
    gtag('consent', 'default', {{ ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' }});
    gtag('consent', 'update', {{ ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' }});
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
  // Comptage sans cookie (GoatCounter) de chaque contact, pour tous les visiteurs.
  var NOMS = {{ tel: 'telephone', wa: 'whatsapp', form: 'formulaire' }};
  window.balayoConv = function (k) {{
    try {{ if (window.goatcounter && window.goatcounter.count && NOMS[k]) window.goatcounter.count({{ path: 'contact-' + NOMS[k], title: 'Contact depuis ' + location.pathname, event: true }}); }} catch (e) {{}}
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
  <p>""" + ("Avec votre accord, nous utilisons des cookies pour mesurer l'efficacité de nos annonces et améliorer le site." if CLARITY_ID else "Avec votre accord, nous utilisons un cookie pour mesurer l'efficacité de nos annonces.") + """ <a href="/politique-de-confidentialite#cookies">En savoir plus</a></p>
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
    if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: 'cookies-' + (v === 'granted' ? 'accepte' : 'refuse'), title: 'Bandeau cookies', event: true });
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
""" + ("""
      <h3>Statistiques de visites sans cookie</h3>
      <p>Nous comptons les visites avec GoatCounter, un outil de mesure d'audience anonyme qui ne dépose aucun cookie, sans suivi d'un site à l'autre ni croisement avec d'autres données, et sert seulement à nos statistiques (pages vues et nombre de clics sur les boutons d'appel, de WhatsApp et d'envoi du formulaire). Ces données sont conservées 25 mois au maximum. Conformément aux recommandations de la CNIL, cette mesure ne nécessite pas votre consentement. Vous pouvez néanmoins vous y opposer : <button type="button" class="btn btn-outline" id="goat-optout">Ne pas être compté sur ce site</button> <span id="goat-etat"></span></p>
      <script>
      (function () {
        var b = document.getElementById('goat-optout'), e = document.getElementById('goat-etat');
        function maj() { var off = false; try { off = localStorage.getItem('skipgc') === 't'; } catch (x) {} e.textContent = off ? 'Vos visites ne sont plus comptées sur ce navigateur.' : ''; b.textContent = off ? 'Être compté à nouveau' : 'Ne pas être compté sur ce site'; }
        b.addEventListener('click', function () { try { if (localStorage.getItem('skipgc') === 't') localStorage.removeItem('skipgc'); else localStorage.setItem('skipgc', 't'); } catch (x) {} maj(); });
        maj();
      })();
      </script>""" if GOAT else "") + """
      <p>Votre choix (accepter ou refuser) est mémorisé dans votre navigateur. Vous pouvez le modifier à tout moment avec le lien « Gérer les cookies » en bas de chaque page. Refuser n'a aucune conséquence sur l'utilisation du site.</p>"""
