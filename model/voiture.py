"""
Module voiture
===============

Ce module définit la classe :class:`Voiture`, représentant un véhicule entrant
dans le parking **DreamPark**.

Chaque voiture est identifiée par son numéro d’immatriculation et ses dimensions
capturées automatiquement par la caméra à l’entrée.  
Elle est associée à un :class:`Client`, et son statut d’abonnement peut influencer
la manière dont elle est garée ou livrée.

Le module interagit avec les classes :class:`Client`, :class:`Place` et :class:`Parking`.
"""

class Voiture:
    """
    Classe Voiture
    ==============

    Représente un véhicule appartenant à un client du système DreamPark.

    **Contexte d’utilisation :**
    -----------------------------
    Lorsqu’un véhicule arrive à l’entrée :
      - La caméra détecte son immatriculation et ses dimensions.
      - Le système détermine si le véhicule peut accéder au parking.
      - Une place est automatiquement attribuée en fonction de la taille.

    Attributs
    ----------
    immatriculation : str
        Numéro d’immatriculation du véhicule.
    longueur : float
        Longueur du véhicule (en mètres).
    hauteur : float
        Hauteur du véhicule (en mètres).
    client : Client | None
        Référence vers le propriétaire du véhicule.
    est_garee : bool
        Indique si la voiture est actuellement garée.

    Méthodes
    ---------
    est_abonne() -> bool
        Retourne True si le propriétaire est abonné à DreamPark.
    afficher_infos() -> str
        Retourne les informations formatées du véhicule.

    Exemple
    --------
    >>> v = Voiture("AB-123-CD", 4.2, 1.8)
    >>> v.afficher_infos()
    'Véhicule AB-123-CD (4.2m x 1.8m)'
    """

    def __init__(self, immatriculation, longueur, hauteur, client=None):
        """Initialise une voiture avec ses dimensions et, optionnellement, son propriétaire."""
        self.immatriculation = immatriculation
        self.longueur = longueur
        self.hauteur = hauteur
        self.client = client
        self.est_garee = False

    def est_abonne(self):
        """Retourne True si le client propriétaire est abonné à DreamPark."""
        if self.client and hasattr(self.client, "est_abonne"):
            return self.client.est_abonne()
        return False

    def afficher_infos(self):
        """Affiche les informations détaillées du véhicule."""
        return f"Véhicule {self.immatriculation} ({self.longueur}m x {self.hauteur}m)"
