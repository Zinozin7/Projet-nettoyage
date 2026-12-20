# Site nettoyage généraliste Balayo — générateur

Même méthode que le site vitres (nettoyage-vitres-idf.fr), contenu propre au ménage et au nettoyage.

- Générer : `cd _sources/balayo-nettoyage && python3 build.py && rm -rf __pycache__` → sortie dans `balayo-nettoyage/`.
- Nom de domaine : balayo.fr (transféré chez OVH le 20 déc. 2026, pas d'e-mail @balayo.fr). Plus tard peut-être balayo-nettoyage.fr : changer SITE dans `layout.py` et le CNAME dans build.py.
- Anciennes adresses GoHighLevel redirigées (ANCIENNES dans pages.py). Ne pas résilier GoHighLevel avant la bascule DNS.
- Suivi (Google Ads, Clarity, GoatCounter) : désactivé tant que le site n'est pas en ligne (`suivi.py`).
- Prix affichés : studio de 20 m² à 200 €, 100 € avec l'avance immédiate (`build.py`). Le prix au m² reste interne.
- Avance immédiate : particuliers seulement, ménage et remise en état à domicile (via Unipros).
- Pas de textile (canapé, tapis, matelas). Avis : uniquement les vrais avis Google, 5/5 sans le nombre.
- Mots interdits : chiffrage, nettoyage soigné, réglé le jour J, contrat, hors heures d'ouverture.
- 1re série (19 déc. 2026) : 31 pages (accueil, particuliers, pros, avance immédiate, zones, contact,
  légales, 7 situations, 8 départements, 8 villes), validée par l'utilisateur le 19 déc. 2026.
  En attente : nom de domaine (puis mise en ligne et suivi Google Ads). Ensuite : ~10 pages par mois, montrées avant publication.
