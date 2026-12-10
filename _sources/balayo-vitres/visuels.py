"""Emplacements d'images par page.

Chaque page a son visuel (fichier attendu dans balayo-vitres/assets/img/visuels/)
et un texte alternatif qui décrit précisément ce visuel : type de vitrage et de bâtiment.
Tant que le fichier n'est pas déposé, la page affiche la photo générique
hero-vitres.jpg avec son texte alternatif d'origine, pour que l'alt corresponde
toujours à l'image réellement affichée.

Pour ajouter une image : la nommer exactement comme ci-dessous (JPG paysage (4:3 ou 16:9),
1200 à 1400 px de large conseillé) et relancer python3 build.py.
"""
import os

from PIL import Image

DOSSIER = os.path.join(os.path.dirname(__file__), "..", "..", "balayo-vitres", "assets", "img", "visuels")

# numéro du prompt -> nom du fichier
FICHIERS = {
    1: "01-raclette-grande-vitre.jpg",
    2: "02-baie-vitree-maison-jardin.jpg",
    3: "03-vitrine-boutique.jpg",
    4: "04-maison-veranda.jpg",
    5: "05-vitrine-parisienne.jpg",
    6: "06-avant-apres-petits-carreaux.jpg",
    7: "07-hall-bureaux-vitre.jpg",
    8: "08-balcon-garde-corps-verre.jpg",
    9: "09-residence-baies-vitrees.jpg",
    10: "10-pavillon-baie-coulissante.jpg",
    11: "11-perche-facade-bureaux.jpg",
}

# chemin de la page -> (numéro du visuel, texte alternatif propre à la page)
PAGES = {
    "/": (8, "Raclette passée sur une vitre de balcon donnant sur la rivière, résultat net et sans traces"),
    "/nettoyage-vitres-particuliers": (2, "Laveur de vitres nettoyant à la raclette la baie vitrée coulissante d'une maison avec jardin fleuri"),
    "/nettoyage-vitres-professionnels": (3, "Laveur de vitres nettoyant à la raclette les grandes baies vitrées du rez-de-chaussée d'un immeuble professionnel"),
    "/nettoyage-vitres-seine-et-marne": (4, "Laveur de vitres nettoyant la véranda d'une maison avec jardin, en Seine-et-Marne"),
    "/nettoyage-vitres-paris": (5, "Laveur de vitres nettoyant à la raclette la vitrine d'une boutique dans une rue haussmannienne de Paris"),
    "/nettoyage-vitres-yvelines": (6, "Avant et après le nettoyage des vitres d'une fenêtre ancienne à petits carreaux, maison en pierre des Yvelines"),
    "/nettoyage-vitres-essonne": (10, "Baie vitrée coulissante d'un pavillon couverte de produit de lavage avant le passage de la raclette, dans l'Essonne"),
    "/nettoyage-vitres-hauts-de-seine": (11, "Laveur de vitres utilisant une perche télescopique sur la façade vitrée d'un immeuble de bureaux, dans les Hauts-de-Seine"),
    "/nettoyage-vitres-seine-saint-denis": (3, "Laveur de vitres passant la raclette sur les vitrines du rez-de-chaussée d'un immeuble de bureaux, en Seine-Saint-Denis"),
    "/nettoyage-vitres-val-de-marne": (8, "Raclette passée sur la fenêtre d'un appartement donnant sur un balcon à garde-corps en verre, dans le Val-de-Marne"),
    "/nettoyage-vitres-val-d-oise": (2, "Nettoyage de la baie vitrée d'une maison de caractère avec jardin fleuri, dans le Val-d'Oise"),
    "/nettoyage-vitres-lagny-sur-marne": (4, "Nettoyage des parois vitrées d'une véranda côté jardin, à Lagny-sur-Marne"),
    "/nettoyage-vitres-torcy": (4, "Lavage de vitres d'une véranda à toit vitré dans le jardin d'une maison, à Torcy"),
    "/nettoyage-vitres-chessy": (9, "Résidence récente aux grandes baies vitrées et balcons vitrés, laveur de vitres au rez-de-chaussée, à Chessy"),
    "/nettoyage-vitres-marne-la-vallee": (7, "Hall d'entreprise aux parois vitrées du sol au plafond, avec perche télescopique et seau de lavage de vitres, à Marne-la-Vallée"),
    "/nettoyage-vitres-vincennes": (8, "Lavage de vitres d'une porte-fenêtre d'appartement avec vue sur les arbres et l'eau, à Vincennes"),
    "/nettoyage-vitres-creteil": (8, "Nettoyage à la raclette de la baie d'un appartement avec balcon vitré et vue sur le lac, à Créteil"),
    "/nettoyage-vitres-saint-maur-des-fosses": (6, "Fenêtre à petits carreaux d'une maison ancienne de Saint-Maur-des-Fossés, avant et après le lavage des vitres"),
    "/nettoyage-vitres-noisy-le-grand": (9, "Immeuble d'habitation très vitré avec baies et garde-corps en verre, nettoyage des vitres du rez-de-chaussée, à Noisy-le-Grand"),
    "/nettoyage-vitres-chelles": (10, "Baie vitrée coulissante d'un pavillon couverte de produit de lavage avant le passage de la raclette, à Chelles"),
    "/nettoyage-vitres-bussy-saint-georges": (9, "Résidence récente aux grandes baies vitrées et balcons vitrés, nettoyage des vitres du rez-de-chaussée, à Bussy-Saint-Georges"),
    "/nettoyage-vitres-serris": (3, "Laveur de vitres passant la raclette sur les grandes vitrines du rez-de-chaussée d'un immeuble, à Serris"),
    "/nettoyage-vitres-montevrain": (2, "Laveur de vitres nettoyant la baie coulissante d'une maison avec jardin, à Montévrain"),
    "/nettoyage-vitres-champs-sur-marne": (7, "Hall aux parois vitrées du sol au plafond, avec perche télescopique et seau de lavage de vitres, à Champs-sur-Marne"),
    "/nettoyage-vitres-pontault-combault": (4, "Laveur de vitres nettoyant la véranda d'un pavillon avec jardin, à Pontault-Combault"),
    "/nettoyage-vitres-meaux": (6, "Fenêtre ancienne à petits carreaux d'une maison en pierre, avant et après le lavage des vitres, à Meaux"),
    "/nettoyage-vitres-neuilly-sur-marne": (8, "Raclette passée sur une vitre de balcon donnant sur la rivière, à Neuilly-sur-Marne"),
    "/nettoyage-vitres-champigny-sur-marne": (2, "Nettoyage à la raclette de la baie vitrée d'une maison avec jardin fleuri, à Champigny-sur-Marne"),
    "/nettoyage-vitres-le-perreux-sur-marne": (4, "Parois vitrées d'une véranda de maison nettoyées côté jardin, au Perreux-sur-Marne"),
    "/nettoyage-vitres-nogent-sur-marne": (8, "Lavage de la vitre d'un balcon à garde-corps en verre avec vue sur les arbres et l'eau, à Nogent-sur-Marne"),
    "/nettoyage-vitres-fontenay-sous-bois": (11, "Laveur de vitres utilisant une perche télescopique sur la façade vitrée d'un immeuble de bureaux, à Fontenay-sous-Bois"),
    "/nettoyage-vitres-apres-travaux": (1, "Laveur de vitres passant la raclette sur une grande vitre, résultat net et sans traces"),
    "/nettoyage-baies-vitrees-verandas": (4, "Laveur de vitres nettoyant la véranda d'une maison avec jardin"),
    "/nettoyage-vitrines-commerces": (5, "Laveur de vitres nettoyant à la raclette la vitrine d'une boutique dans une rue haussmannienne"),
    "/nettoyage-vitres-etat-des-lieux": (10, "Baie vitrée coulissante couverte de produit de lavage avant le passage de la raclette"),
}

# Images très larges (avant/après) : affichées en entier, sans encadré flottant.
LARGES = {6}

GENERIQUE = ("/assets/img/hero/hero-vitres.jpg", 844, 1500)


def visuel(path, alt_defaut):
    """Renvoie (src, largeur, hauteur, alt, large) pour la page."""
    if path in PAGES:
        num, alt = PAGES[path]
        nom = FICHIERS[num]
        if os.path.exists(os.path.join(DOSSIER, nom)):
            w, h = Image.open(os.path.join(DOSSIER, nom)).size
            return f"/assets/img/visuels/{nom}", w, h, alt, num in LARGES
    src, w, h = GENERIQUE
    return src, w, h, alt_defaut, False
