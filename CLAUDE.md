# Projet nettoyage — mémoire du projet

Toujours répondre en **français**. L'utilisateur n'est pas technicien : étapes simples, une action à la fois.

## Entreprise
- Balayo, Flow Digital Resell SASU, 28 avenue de la Victoire, 77400 Lagny-sur-Marne, 07 86 43 80 05, RCS Meaux 953 791 860.
- Services à la personne **uniquement via la coopérative Unipros** (n° SAP850484650). Formule : « Balayo est membre de la coopérative Unipros, organisme de services à la personne déclaré ». Pas de logo Unipros tant qu'Unipros ne l'a pas fourni (demande envoyée en décembre 2026).
- Avance immédiate et crédit d'impôt : **particuliers seulement**, jamais pour les pros.
- Vitres : prix plein 90 €, « à partir de 45 € avec l'avance immédiate » (confirmé).
- Intervention sous 48 h : confirmé vrai par l'utilisateur (15 déc. 2026), utilisable dans les annonces ; NE PAS l'écrire sur le site pour le moment (demande du 15 déc. 2026).
- Google : afficher 5/5, **jamais le nombre d'avis**.
- Une seule fiche Google Business Profile (Balayo, Torcy). Ne jamais inventer d'avis ou de témoignage.
- Références en attente d'accord : un syndic (une résidence). Ne rien publier sans leur accord écrit.

## Vocabulaire
- Oui : « nettoyage de vitres », « devis », « laveur », « lavage », « sans traces », « ponctuel ou récurrent », « au moment qui vous arrange ».
- Non : « chiffrage », « nettoyage soigné », « réglé le jour J », « contrat », « hors heures d'ouverture ».
- Départements toujours écrits en entier (Seine-et-Marne, pas 77 seul).

## Site 1 : nettoyage-vitres-idf.fr (en ligne)
- Sources : `_sources/balayo-vitres/` (build.py, pages.py, layout.py, content_departements.py, content_villes.py, content_villes2.py, situations.py, visuels.py).
- Générer : `cd _sources/balayo-vitres && python3 build.py && rm -rf __pycache__` → sortie dans `balayo-vitres/`.
- Publier : `cp -r balayo-vitres/. /home/user/nettoyage-vitres-idf/` puis commit + push sur `main` du dépôt `Zinozin7/nettoyage-vitres-idf` (hébergement : GitHub Pages ; nom de domaine et DNS chez OVH, registrar uniquement : 4 enregistrements A vers 185.199.108-111.153 + CNAME www → zinozin7.github.io). Cloner ce dépôt s'il n'est pas présent.
- Travail du dépôt projet-nettoyage : branche `claude/blissful-dijkstra-2vliw4`.
- Accès réseau permanent autorisé à nettoyage-vitres-idf.fr pour vérifier les mises en ligne. Les accès à des sites tiers (concurrents) sont temporaires et retirés après analyse ; ne jamais contourner un blocage anti-robot.
- Google Ads : campagne vitres active depuis ~7 déc. 2026, aucun appel confirmé au 14 déc. Suivi dans `_sources/balayo-vitres/suivi.py`, ACTIF depuis le 14 déc. 2026 : GADS_ID = AW-18470076142, conversion « Vitres – Formulaire devis » (libellé eUhhCIu0xMwdEO79m-dE) et « Vitres – Clic téléphone » (libellé zftFCLerxcwdEO79m-dE) et « Vitres – Clic WhatsApp » (libellé -bnUCKbcvcwdEO79m-dE) : balise chargée seulement après « Accepter » du bandeau cookies, conversions formulaire (le code ignore une valeur « Candidature » si ce choix est remis un jour ; retiré du formulaire le 14 déc. 2026), clic téléphone, clic WhatsApp. En attente : objectifs de la campagne vitres, puis ses rapports (résumé, termes de recherche, annonces, paramètres).
- Budget campagne vitres : 10 €/jour jusqu'au 2 janv. 2027, puis 20 €/jour pendant ~3 semaines (décision du 16 déc. 2026), bilan vers le 20-25 janv. (~100 clics). Ne pas monter le plafond CPC (5 €). Le 15 déc. : URL finale corrigée (balayo.fr → nettoyage-vitres-idf.fr), exclusions ajoutées, 7 titres + 2 descriptions, 4 liens annexes. 16 déc. : 4 accroches (Intervention sous 48 h, Avance immédiate -50 %, Devis gratuit, Partout en Île-de-France ; « Membre Unipros » refusé par l'utilisateur), exclusions « nettoyer » et "lave vitre". 1er jour : CTR 12,8 % (contre 3,6 %).
- 18 déc. 2026 : composant Appel déjà en place dans la campagne vitres (numéro de transfert Google, appels comptés comme conversions ; ne jamais activer l'enregistrement audio). Suffixe d'URL ajouté : utm_source=google&utm_medium=cpc&utm_campaign=vitres. Clarity 18 déc. : visiteur mobile venu de l'annonce, 8 s, a défilé sans s'arrêter sur le haut de page, arrêt sur le bloc « Vous ne payez que la moitié » (cite l'Urssaf) puis départ ; à confirmer sur 10-20 visites avant de modifier le premier écran mobile ou ce bloc.
- 18 déc. 2026 : objectif « Envoi de formulaire de lead » en « Mauvaise configuration » (Vitres – Formulaire devis n'avait jamais reçu de signal, aucun devis envoyé) → test fait par l'utilisateur (formulaire « TEST » après Accepter, e-mail bien reçu) : 1 conversion de test à ne pas compter. Vérifier le 19 déc. que l'état passe à Active. Rapport type de clic (toute la période) : 786 impr., 33 clics, 127 €, 0 appel depuis le bouton Appel (385 affichages) ; les visiteurs passent par le site avant d'appeler. « Appels à partir des annonces » : durée minimale 60 s (vérifié 18 déc.), nombre passé à « Une » le 18 déc.. Horaires du composant Appel : 24 h/24, laissés tels quels (appels en pratique 9 h-17 h). Fuseau du compte : Paris.
- 21 déc. 2026 : les 3 conversions Vitres (formulaire, clic téléphone, clic WhatsApp) sont passées de « Mauvaise configuration » à « En attente de conversions » : signaux bien reçus, suivi OK. Les tests (visites sans clic sur l'annonce) ne sont pas comptés comme conversions.
- Clarity 22 déc. 2026 : visite mobile de 1 min 06 : cartes services (~15 s), ~35 s sur le bloc « Vous ne payez que la moitié » (lu en entier, étapes Urssaf + exemple 90 € → 45 €), puis retour en haut (titre, boutons Devis / Appeler) ~6 s et fin. Intérêt réel ; le bloc avance immédiate est lu, pas fui. Piste (à confirmer) : montrer l'exemple 90 € → 45 € plus haut. Venait de Google Ads (confirmé par l'utilisateur) ; aucun appel ni message ensuite.
- Export GoatCounter du 22 déc. 2026 (visites depuis le 18 déc., heures de Paris = UTC+1) : le suffixe d'URL fonctionne (colonne Referrer scheme = « c » pour les visites de l'annonce). Visiteurs de l'annonce : 18 déc. 12 h 54, 21 déc. 15 h 25, 16 h 53, 17 h 38 : tous sur téléphone Android, tous arrivés sur l'accueil, aucun n'a vu une 2e page ni la page contact ; 2 ont accepté les cookies (vidéos Clarity 8 s et 1 min 06), 2 ont ignoré le bandeau, 0 refus. Autres lignes : test de l'utilisateur (18 déc. 19 h 44, Windows, /contact), robots (Canada, Hongrie, Linux). L'export CSV se fait depuis https://balayo.goatcounter.com/settings/export (bouton du bas) ; il arrive par e-mail.
- 22 déc. 2026 : analyse de vitclean.fr (Lyon, même modèle de site) dans `docs/analyse-vitclean.md` ; idée principale : estimation du prix en ligne (attend la grille de prix de l'utilisateur). Accès réseau retiré.
- 22 déc. 2026 : 2 clics de l'annonce (vus dans GoatCounter Campaigns « vitres »), cookies refusés, donc pas de vidéo Clarity ; aucun appel. Décision : ne pas rendre le bandeau insistant (refus = aussi simple qu'accepter, CNIL).
- Export GoatCounter du 23 déc. 2026 : 22 déc. = 4 visites de l'annonce (13 h 01 iPhone, cookies refusés ; 13 h 24 Android ; 19 h 31 Mac ; 22 h 44 Mac Île-de-France). Le visiteur de 22 h 44 est le 1er à aller plus loin : accueil → contact (~1 min, 22 h 45) → particuliers (22 h 46) → accueil (22 h 48), sans toucher au bandeau (pas de Clarity) et sans envoyer le formulaire (aucun message, à vérifier dans les spams / conversions Google Ads). Le soir = pas d'appel possible → le formulaire, WhatsApp et l'estimation du prix comptent. Robots : 7 visites simultanées depuis Dubaï (22 déc. 11 h 17, page particuliers) et 2 depuis les États-Unis (3 h 23, page professionnels), à ignorer.
- 23 déc. 2026 : formulaire de contact raccourci et PUBLIÉ : 4 champs (nom, « Téléphone ou e-mail » = champ telephone_ou_email, commune, message facultatif) + encadré WhatsApp au-dessus (« Plus simple ? Écrivez-nous sur WhatsApp, une photo de vos fenêtres suffit »). Captures : docs/captures/formulaire-avant-apres.png. Test d'envoi à faire par l'utilisateur.
- Méthode Google Ads réutilisable pour toute campagne : `docs/methode-google-ads.md`.
- Microsoft Clarity (enregistrements de visites) : ACTIF depuis le 16 déc. 2026, CLARITY_ID = zu6vanc374 (projet « Nettoyage vitres IDF »). Chargé seulement après « Accepter » ; textes du bandeau et de la confidentialité changent automatiquement.
- GoatCounter (statistiques de visites SANS cookie, exempté de consentement CNIL) : ACTIF depuis le 16 déc. 2026, compte « balayo » (balayo.goatcounter.com). Compte aussi les clics du bandeau : événements « cookies-accepte » / « cookies-refuse ». Bouton d'opposition dans la page confidentialité (localStorage skipgc). 17 déc. : confidentialité mise à jour (mesure anonyme, conservation 25 mois) ; réglages GoatCounter FAITS le 18 déc. : Individual pageviews coché (pour l'export CSV), rétention 760 jours (limite CNIL 25 mois), région pour tous les pays. Suffixe d'URL Google Ads proposé : utm_source=google&utm_medium=cpc&utm_campaign=vitres (case « Campaigns » de GoatCounter). check.js montre des erreurs ERR_TUNNEL pour gc.zgo.at : normal (hôte non autorisé dans le bac à sable).
- 16 déc. 2026 : sur mobile (≤ 900 px), haut de page réorganisé : texte et boutons Devis / Appeler avant la photo (règle ajoutée à la fin de balayo-vitres/assets/css/style.css). Captures avant/après : docs/captures/.
- Search Console : propriété « Domaine » ; sitemap soumis avec l'URL complète `https://nettoyage-vitres-idf.fr/sitemap.xml`. Je n'ai pas accès aux données : l'utilisateur envoie captures ou exports.

## À faire (liste courante, à rappeler à l'utilisateur)
- Indexations Search Console : TOUTES les pages du site ont été demandées (fin déc. 2026). Prochaines : les nouvelles pages de la vague de janvier.
- Tous les 2-3 jours : captures Google Ads (termes de recherche), GoatCounter (case Campaigns « vitres »), vidéos Clarity de plus de 5 s (filmées en .mp4).
- Prochaine étape site (décidée le 22 déc. 2026, à faire plus tard) : estimation du prix en ligne sur l'accueil mobile, inspirée de vitclean.fr (voir docs/analyse-vitclean.md) ; demander la grille de prix (fenêtre, baie, velux, véranda, minimum) le moment venu.
- Bilan fin janv. 2027 : calcul de rentabilité (demander : gain net d'une prestation à 90 € après Unipros/déplacement, montant moyen particulier, passages par an). Coût réel du clic ~3,90 €. Règle proposée le 22 déc. : si ~100 clics n'apportent pas 2-3 contacts sérieux, pause de la campagne et priorité au référencement gratuit. Stratégie d'enchères actuelle : Maximiser les clics ; passer à Maximiser les conversions seulement après ~15-30 conversions.
- Idée validée le 22 déc. 2026 : mettre en avant les passages réguliers (entretien récurrent) pour la rentabilité. Sur le site et dans les annonces, jamais le mot « contrat » : dire « passage régulier », « ponctuel ou récurrent ». À construire avec l'estimation du prix (fréquences, éventuel avantage, prix : à demander à l'utilisateur).
- 2 janv. 2027 : budget vitres à 20 €/jour. Vers le 10 janv. : vague de pages (montrer avant publication).

## Méthode SEO mensuelle (inspirée de Nova Clean)
Analyse complète et liste des communes couvertes par Nova Clean : **`docs/analyse-novaclean.md`** (ne pas redemander le plan du site à l'utilisateur).

Nova Clean (nova-clean.fr, ~9 200 pages) croise chaque service avec chaque ville, code postal dans l'URL et le titre, + guides pratiques. On reprend **la méthode, pas le volume** (risque de sanction « contenu produit en masse » pour un site neuf).

Chaque mois (vers le 10) :
1. Demander à l'utilisateur ses captures Search Console (Performances + Pages) et vérifier que la vague précédente est indexée.
2. Ajouter **une vague d'environ 10 pages** : nouvelles villes (rayonner depuis Lagny vers toute l'Île-de-France), et/ou pages par situation, et/ou guides. Chaque page avec un **vrai texte local distinct**, code postal dans le titre.
3. Mettre à jour les cartes des pages département et le sitemap (automatique via build.py).
4. **Montrer à l'utilisateur la liste et le contenu des nouvelles pages (ce qu'elles promettent) et attendre son accord avant de publier.** Puis vérifier (43+ pages, liens, mobile, mots interdits), publier, vérifier en ligne.
5. Donner à l'utilisateur la **liste des URL à indexer** dans Search Console (Inspection de l'URL → Demander une indexation), ~10 par jour maximum, en tapant l'adresse sans espace ni caractère autour.

### Historique des vagues
- Nov. 2026 : 23 pages (accueil, particuliers, pros, zones, contact, légales, 8 départements, 8 villes).
- 11 déc. 2026 : +20 pages → 43. Villes : Chelles, Bussy-Saint-Georges, Serris, Montévrain, Champs-sur-Marne, Pontault-Combault, Meaux, Neuilly-sur-Marne, Champigny-sur-Marne, Le Perreux-sur-Marne, Nogent-sur-Marne, Fontenay-sous-Bois. Situations : après travaux, baies vitrées et vérandas, vitrines de commerces, état des lieux. Guides : avance immédiate, traces, fréquence (+ page /guides).
- Prochaine vague prévue : vers le 10 janvier 2027.

### Suivi Search Console
- 13 déc. 2026 (export) : premières impressions le 11 déc. : 8 impressions, 0 clic, position moyenne ~77. Pages vues : Lagny (5), Seine-et-Marne (2), Yvelines (1). Requêtes : « nettoyage vitres 77 », « vitrier lagny sur marne », « nettoyage vitres yvelines », « nettoyage de bureaux a lagny sur marne » (→ à viser par le site nettoyage 94).
- 16 déc. 2026 (export) : impressions en hausse 8 → 13 → 19 → 20 par jour (11-14 déc.), 60 au total, 0 clic, position ~72. Pages : Yvelines (20), Lagny (14), Seine-et-Marne (9), Essonne (6, position 54), Torcy (6), après travaux (3, 1re page de la vague du 11 déc. vue). Requêtes avec numéro de département (77, 78, 91) : titres déjà « Département (numéro) ». Hors sujet : vitrier, vitres teintées.
- 17 déc. 2026 (export) : 15 déc. = 21 impressions (stable), 81 au total, 0 clic, position ~72. Essonne meilleure page (position ~58). Données Search Console en retard de ~2 jours.

- 21 déc. 2026 (export, données jusqu'au 19 déc.) : 173 impressions au total, 0 clic ; ~21-25 impressions/jour (stable) ; position moyenne en amélioration : 77 (11 déc.) → 59 (19 déc.). Meilleures positions : « nettoyage vitres 91 » ~42, page Essonne ~50, « nettoyage vitres veranda » et page baies vitrées ~11 (1 impression), page après travaux ~57 (« nettoyer vitre après chantier »). Page Yvelines la plus vue (54). Idées pour la vague de janvier : Versailles (6 impressions, pos. 83), Corbeil-Essonnes, Essonne en général (meilleur département). Hors sujet : vitrier, vitres teintées, terrasse.

### Indexations demandées dans Search Console
- 11 déc. 2026 : / , /nettoyage-vitres-particuliers, /nettoyage-vitres-lagny-sur-marne, /nettoyage-vitres-torcy, /nettoyage-vitres-seine-et-marne.
- Lot 1 de la file (10 pages, guide-avance-immediate → champigny-sur-marne) : fait entre le 18 et le 22 déc. 2026 (l'utilisateur a demandé « la suite » le 22 déc.). Lot 2 (8 pages) : déjà indexé (confirmé par l'utilisateur). Lot 3 donné ensuite (10 pages : professionnels, Essonne, Yvelines, Val-de-Marne, Paris, Hauts-de-Seine, Seine-Saint-Denis, Val-d'Oise, Noisy-le-Grand, zones d'intervention)  ; lot 3 et lot 4 faits (Chessy, Marne-la-Vallée, Vincennes, Créteil, Saint-Maur-des-Fossés, pourquoi-vitres-traces, frequence-nettoyage-vitres, contact). Pages légales : non demandées.

### File d'attente d'indexation (dans l'ordre, ~10 par jour)
/guide-avance-immediate-nettoyage-vitres, /nettoyage-baies-vitrees-verandas, /nettoyage-vitrines-commerces, /nettoyage-vitres-chelles, /nettoyage-vitres-apres-travaux, /nettoyage-vitres-montevrain, /nettoyage-vitres-bussy-saint-georges, /nettoyage-vitres-serris, /nettoyage-vitres-pontault-combault, /nettoyage-vitres-champigny-sur-marne, puis /nettoyage-vitres-etat-des-lieux, /nettoyage-vitres-champs-sur-marne, /nettoyage-vitres-meaux, /nettoyage-vitres-neuilly-sur-marne, /nettoyage-vitres-le-perreux-sur-marne, /nettoyage-vitres-nogent-sur-marne, /nettoyage-vitres-fontenay-sous-bois, /guides. Le reste est laissé à la découverte via le sitemap.

## Site 2 : nettoyage 94 (prochain projet)
- 15 déc. 2026 : l'utilisateur n'a pas encore l'accès au site actuel (balayo.fr) ; demande faite pour récupérer le nom de domaine et y mettre tout ce qu'on a codé. En attendant : pas de Clarity ni de balise sur ce site, seules les actions dans Google Ads sont possibles.
Refonte du site de ménage général avec la même méthode (avance immédiate, pages département/ville/service). Ancien site Balayo à remplacer : ne pas le supprimer avant que le nouveau soit en ligne, prévoir des redirections. Ensuite, liens croisés entre les deux sites. En attente : liste des services, nom de domaine, adresse de l'ancien site, tarif de départ.
