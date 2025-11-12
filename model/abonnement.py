"""
Module abonnement
=================

Ce module définit la classe :class:`Abonnement`, représentant la souscription
d’un client au service de stationnement **DreamPark**.

Un abonnement permet :
  - d’obtenir des avantages personnalisés (livraison, entretien, etc.),
  - de réserver automatiquement une place (Pack Garanti),
  - d’être prioritaire lors de la prise en charge d’un véhicule.

L’abonnement est lié à un client et possède une durée de validité
déterminée par une date de début et une date de fin.

Ce module fait partie du modèle logique du système DreamPark et interagit
avec les classes :class:`Client`, :class:`Service`, et :class:`Parking`.
"""

class Abonnement:
    """
    Classe Abonnement
    =================

    Représente un abonnement client à **DreamPark**.

    **Contexte d’utilisation :**
    -----------------------------
    Lorsqu’un client souscrit à un abonnement :
      1. Il choisit le type d’offre (Standard, Premium, Garanti).
      2. Le système active l’abonnement pour une période donnée.
      3. À expiration, l’abonnement devient inactif.
      4. Les avantages restent disponibles tant que l’abonnement est actif.

    Attributs
    ----------
    label : str
        Type d’abonnement (ex : "Standard", "Premium", "Garanti").
    actif : bool
        Indique si l’abonnement est actuellement actif.
    date_debut : str
        Date de début de validité.
    date_fin : str
        Date de fin de validité.

    Méthodes
    ---------
    activer()
        Active l’abonnement et le rend valide.
    desactiver()
        Désactive l’abonnement (expiration ou résiliation).
    est_actif() -> bool
        Retourne True si l’abonnement est encore valide.
    avantages() -> list[str]
        Retourne la liste des services inclus selon le type d’abonnement.

    Exemple
    --------
    >>> abo = Abonnement("Premium", False, "2025-01-01", "2025-12-31")
    >>> abo.activer()
    >>> abo.est_actif()
    True
    >>> abo.avantages()
    ['Livraison véhicule', 'Entretien prioritaire']
    """

    def __init__(self, label, actif=False, date_debut=None, date_fin=None):
        """Initialise un nouvel abonnement DreamPark."""
        self.label = label
        self.actif = actif
        self.date_debut = date_debut
        self.date_fin = date_fin

    def activer(self):
        """Active l’abonnement."""
        self.actif = True

    def desactiver(self):
        """Désactive l’abonnement."""
        self.actif = False

    def est_actif(self):
        """Retourne True si l’abonnement est actuellement valide."""
        return self.actif

    def avantages(self):
        """Retourne la liste des avantages offerts selon le type d’abonnement."""
        if self.label.lower() == "standard":
            return ["Stationnement garanti"]
        elif self.label.lower() == "premium":
            return ["Livraison véhicule", "Entretien prioritaire"]
        elif self.label.lower() == "garanti":
            return ["Réservation automatique", "Maintenance incluse"]
        else:
            return []
