"""
Module service
==============

Ce module définit la classe :class:`Service` et ses sous-classes potentielles
(livraison, entretien, maintenance) utilisées dans le système **DreamPark**.

Chaque service est lié à un client ou un véhicule et possède une période
de validité, un état (actif/inactif), et éventuellement un rapport d’exécution.

Ce module est utilisé pour la gestion des services personnalisés réservés
aux abonnés du parking DreamPark.
"""

class Service:
    """
    Classe Service
    ==============

    Représente un service proposé par le parking DreamPark.

    **Contexte d’utilisation :**
    -----------------------------
    Lorsqu’un client abonné souhaite bénéficier d’un service (livraison, entretien...),
    une instance de :class:`Service` est créée, activée, puis clôturée à la fin
    de la prestation.

    **Sous-classes possibles :**
    - Livraison
    - Entretien
    - Maintenance

    Attributs
    ----------
    type_service : str
        Type de service ("livraison", "entretien", "maintenance").
    date_debut : str
        Date de début du service.
    date_fin : str
        Date de fin du service.
    actif : bool
        Indique si le service est actuellement actif.
    rapport : str
        Description ou rapport de service.

    Méthodes
    ---------
    activer()
        Active le service.
    desactiver()
        Désactive le service.
    generer_rapport(description: str)
        Crée un rapport textuel associé à la prestation.

    Exemple
    --------
    >>> s = Service("livraison", "2025-01-01", "2025-01-01")
    >>> s.activer()
    >>> s.generer_rapport("Livraison effectuée avec succès.")
    >>> s.desactiver()
    """

    def __init__(self, type_service, date_debut, date_fin, actif=False):
        """Initialise un service DreamPark avec ses dates et son type."""
        self.type_service = type_service
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.actif = actif
        self.rapport = ""

    def activer(self):
        """Active le service."""
        self.actif = True

    def desactiver(self):
        """Désactive le service."""
        self.actif = False

    def generer_rapport(self, description):
        """Génère un rapport de service."""
        self.rapport = description
