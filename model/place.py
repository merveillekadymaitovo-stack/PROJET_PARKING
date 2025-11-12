"""
Module place
============

Ce module définit la classe :class:`Place`, représentant un emplacement
de stationnement dans le parking **DreamPark**.

Chaque place est identifiée par :
  - un identifiant unique,
  - un niveau (étage),
  - des dimensions maximales (longueur, hauteur),
  - et un état (libre ou occupée).

Le module est utilisé par :class:`Parking` pour gérer les entrées et sorties
de véhicules en fonction de leur taille.
"""

class Place:
    """
    Classe Place
    ============

    Représente une place de stationnement dans le parking DreamPark.

    **Contexte d’utilisation :**
    -----------------------------
    Lorsqu’un véhicule arrive :
      - Le système recherche une place libre adaptée à ses dimensions.
      - La place est ensuite marquée comme occupée jusqu’à la sortie du véhicule.

    Lorsqu’un véhicule sort :
      - La place est libérée et redevient disponible pour un autre client.

    Attributs
    ----------
    id : str
        Identifiant unique de la place (ex : "A12").
    niveau : int
        Niveau (ou étage) du parking.
    longueur : float
        Longueur maximale autorisée du véhicule.
    hauteur : float
        Hauteur maximale autorisée du véhicule.
    occupee : bool
        Indique si la place est actuellement occupée.

    Méthodes
    ---------
    est_disponible() -> bool
        Retourne True si la place est libre.
    occuper()
        Marque la place comme occupée.
    liberer()
        Rend la place de nouveau disponible.

    Exemple
    --------
    >>> p = Place("B12", 2, 5.0, 2.0)
    >>> p.est_disponible()
    True
    >>> p.occuper()
    >>> p.est_disponible()
    False
    >>> p.liberer()
    >>> p.est_disponible()
    True
    """

    def __init__(self, id, niveau, longueur, hauteur):
        """Initialise une place libre avec ses caractéristiques."""
        self.id = id
        self.niveau = niveau
        self.longueur = longueur
        self.hauteur = hauteur
        self.occupee = False

    def est_disponible(self):
        """Retourne True si la place est libre."""
        return not self.occupee

    def occuper(self):
        """Marque la place comme occupée."""
        self.occupee = True

    def liberer(self):
        """Libère la place et la rend disponible."""
        self.occupee = False
