# Méthode d'analyse et d'optimisation d'une campagne Google Ads (Balayo)

Méthode appliquée le 14-15 déc. 2026 à la campagne « Nettoyage vitre » (site nettoyage-vitres-idf.fr).
À réutiliser pour toute autre campagne Balayo. Résultats détaillés : `docs/analyse-concurrence-ads.md`.

L'utilisateur n'est pas technicien : une étape à la fois, en français, captures d'écran à l'appui.

## Étape 0 – Vérifier la page d'arrivée (le piège n° 1)
- Ouvrir **Annonces** : sous le titre, vérifier le domaine affiché (ex. www.balayo.fr au lieu de nettoyage-vitres-idf.fr).
- Le 15 déc. 2026, la campagne vitres envoyait vers balayo.fr (site ménage général) : clics perdus, suivi impossible, qualité basse.
- L'URL finale doit mener à la page **du service recherché**.

## Étape 1 – Suivi des conversions (avant toute analyse)
- Balise Google (gtag) chargée **seulement après « Accepter »** du bandeau cookies (CNIL), bouton « Refuser » aussi visible.
- 3 conversions de site, toutes « Site Web » → catégorie adaptée → **Manuellement (avec du code)**, valeur identique 1 €, nombre « Une », suivi avancé décoché :
  - Formulaire de devis envoyé (catégorie « Envoi de formulaire de lead ») ;
  - Clic sur le numéro de téléphone (catégorie « Contact ») ;
  - Clic sur WhatsApp (catégorie « Contact »).
- Dans « Conversions à partir d'appels téléphoniques » : ne PAS cocher (numéro de renvoi Google = configuration lourde).
- Code : voir `_sources/balayo-vitres/suivi.py` (GADS_ID + libellés, écouteur de clics tel:/wa.me, bandeau).
- Tester (Playwright) : rien n'est envoyé sans accord ; chaque action envoie le bon `send_to`.
- Vérifier ensuite **Objectifs** de la campagne : catégories « Envoi de formulaire de lead », « Contact », « Lead par téléphone » ; Itinéraire / Engagement non utilisés.

## Étape 2 – Rapports à demander (Google Ads → Télécharger en CSV, « Toute la période »)
1. Mots clés (Réseau de Recherche) : impressions, CTR, coût, clics, CPC, état (« faible qualité »).
2. Termes de recherche : ce que les gens ont vraiment tapé.
3. Mots clés à exclure.
4. Détails / performances des composants : titres, descriptions, liens annexes, appel.
5. Insights sur les enchères : concurrents, taux d'impressions, haut de page, tout en haut.
6. Paramètres : budget, stratégie d'enchères (et plafond CPC), zones (option « Présence » et non « Présence ou intérêt »).

## Étape 3 – Grille d'analyse
| Question | Où regarder | Repère |
|---|---|---|
| L'annonce est-elle vue ? | Impressions, taux d'impressions | État « diffusion limitée » → cliquer pour la raison |
| Donne-t-elle envie ? | CTR | < 5 % = annonce à retravailler |
| Les clics viennent-ils de clients ? | Termes de recherche | « comment », produits, emploi = argent perdu |
| Bloque-t-on des clients ? | Mots clés à exclure | Exclusions trop larges |
| Le volume suffit-il pour juger ? | Clics | ~1 contact pour 10 à 20 clics ; ne pas conclure avant |
| Où se place-t-on ? | Insights enchères | « Tout en haut de page » |

Distinguer le particulier **qui veut payer un service** de celui **qui veut le faire lui-même**. L'utilisateur connaît sa clientèle : en cas de doute sur une exclusion, suivre son avis (ex. « femme de ménage vitre » = cherche à payer peu → exclu).

## Étape 4 – Actions types
- **Exclusions au niveau campagne** (requête large) : comment, soi meme, fait maison, astuce, tuto, nettoyant, produit, robot, emploi, recrutement, salaire, formation, voiture, acheter, achat, meilleur, comparatif, pas cher (adapter au service).
- **Titres** (15 max, 30 caractères, compter avec un script) : garder les existants, ajouter prix « Dès X € », « -50 % immédiat » (particuliers), « Noté 5/5 sur Google » (jamais le nombre d'avis), « Partout en Île-de-France », « Ponctuel ou récurrent », « Intervention sous 48 h » (vrai, annonces seulement, pas sur le site), un titre avec « Entreprise … ».
  Éviter les formules qui attirent les bricoleurs (« sans traces » dans un titre).
- **Descriptions** (4 max, 90 caractères) : une avec le prix et l'avance immédiate (« vous ne payez que 50 % »), une avec « laveurs … à domicile et en entreprise, partout en Île-de-France ».
  Ne pas écrire « Urssaf » dans les annonces (fait peur).
- **Composants** : 4 liens annexes (25 / 35 / 35 caractères) vers les pages du site (particuliers, professionnels, une page situation, contact) — vérifier chaque URL en ligne (code 200) ; 4 accroches (25 caractères) : Intervention sous 48 h, Avance immédiate -50 %, Devis gratuit, Membre Unipros.
- **Enchères** : rester en « Maximiser les clics » tant qu'il n'y a pas ~15 conversions mesurées, puis passer à « Maximiser les conversions ».
- Ne pas augmenter le budget avant d'avoir corrigé page d'arrivée, exclusions et annonces.

## Étape 5 – Concurrence
- Insights sur les enchères (segmenter par jour de la semaine).
- Sites concurrents : accès réseau **temporaire** accordé par l'utilisateur, retiré après analyse ; jamais contourner un anti-robot.
- Annonces concurrentes : Centre de transparence des annonces Google (captures envoyées par l'utilisateur), pas de recherches Google automatisées.
- Prévisualiser ses annonces avec Outils → Aperçu et diagnostic des annonces (ne fausse pas les statistiques).

## Étape 6 – Suivi
- Chaque semaine au début : termes de recherche + insights enchères.
- Après 2-3 semaines : titres peu utilisés à remplacer, mot clé générique sans contact à mettre en pause.
- Microsoft Clarity (enregistrements de visites, après « Accepter ») pour comprendre ce que font les visiteurs.

## Règles Balayo à respecter dans toute annonce
Vocabulaire et faits : voir `CLAUDE.md` (avance immédiate et crédit d'impôt = particuliers seulement ; Unipros ; 5/5 sans nombre d'avis ; mots interdits : chiffrage, nettoyage soigné, réglé le jour J, contrat, hors heures d'ouverture ; départements écrits en entier).

## Si le site n'est pas (encore) accessible
Cas de balayo.fr au 15 déc. 2026 : pas d'accès au site. Faire tout de suite ce qui se règle dans Google Ads (étapes 2 à 5 : rapports, exclusions, annonces, composants, concurrence, URL finale vers la meilleure page existante). Reporter ce qui demande de modifier le site (balise et conversions de l'étape 1, Clarity) à la récupération des accès.
