"""Images des pages.

Pour l'instant, une seule vraie photo d'intervention sert de visuel principal :
assets/img/photos/hero-accueil.jpg (avant/après d'un four et d'un chauffe-eau).
Les pages qui ont une photo propre sont listées dans PAGES.
Ne jamais utiliser de photo qui ne vient pas d'une vraie intervention Balayo.
"""

GENERIQUE = ("/assets/img/photos/hero-accueil.jpg", 1600, 1200,
             "Avant et après le nettoyage d'un four et du dessus d'un chauffe-eau par Balayo")

# chemin de la page -> (fichier, largeur, hauteur, texte alternatif)
PAGES = {
    "/nettoyage-diogene": ("/assets/img/photos/nettoyage-diogene-avant.jpg", 1408, 768,
                           "Pièce encombrée de vêtements, de sacs et de bouteilles avant un nettoyage Diogène"),
    "/debarras": ("/assets/img/photos/nettoyage-diogene-avant.jpg", 1408, 768,
                  "Pièce encombrée de vêtements, de sacs et de bouteilles avant un débarras par Balayo"),
}


# Pages professionnelles : pas de photo tant qu'il n'y a pas de vraie photo de locaux pro
# (la photo four/chauffe-eau est une intervention chez un particulier).
SANS_PHOTO = {"/nettoyage-terrasse", "/nettoyage-professionnels", "/entretien-de-locaux-professionnels", "/nettoyage-de-fin-de-chantier"}


def visuel(path, alt_defaut):
    """Renvoie (src, largeur, hauteur, alt, large) pour la page, ou None : pas de photo."""
    if path in SANS_PHOTO:
        return None
    if path in PAGES:
        src, w, h, alt = PAGES[path]
        return src, w, h, alt, False
    src, w, h, alt = GENERIQUE
    return src, w, h, alt, False
