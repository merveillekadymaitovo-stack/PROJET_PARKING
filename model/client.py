"""
Module client
=============

Ce module définit la classe :class:`Client`, représentant un utilisateur
du parking **DreamPark**.

Un client peut :
  - enregistrer une ou plusieurs voitures,
  - souscrire à des abonnements,
  - demander des services personnalisés (livraison, entretien),
  - bénéficier du pack garanti qui lui réserve une place automatiquement.

Ce module fait partie du modèle métier de DreamPark et interagit avec les
classes :class:`Voiture`, :class:`Abonnement`, et :class:`Service`.
"""

class Client:
    """
    Classe Client
    =============

    Représente un client du parking DreamPark.

    **Contexte d’utilisation :**
    -----------------------------
    Le client interagit avec le système via :
      - la borne à l’entrée/sortie du parking,
      - ou l’interface téléphonique pour les services à distance.

    Attributs
    ----------
    nom : str
        Nom complet du client.
    adresse : str
        Adresse du client (utile pour les livraisons de véhicule).
    abonnements : list[Abonnement]
        Liste des abonnements actifs du client.
    voitures : list[Voiture]
        Liste des véhicules enregistrés par le client.

    Méthodes
    ---------
    ajouter_voiture(voiture: Voiture)
        Ajoute une voiture au compte du client.
    est_abonne() -> bool
        Retourne True si le client possède au moins un abonnement actif.
    demander_service(service: str)
        Simule la demande d’un service spécifique (livraison, entretien...).

    Exemple
    --------
    >>> c = Client("Alice Martin", "12 rue du Parc")
    >>> c.ajouter_voiture(Voiture("AB-123-CD", 4.2, 1.8))
    >>> c.est_abonne()
    False
    """

    def __init__(self, nom, adresse):
        """Initialise un nouveau client du parking DreamPark."""
        self.nom = nom
        self.adresse = adresse
        self.abonnements = []
        self.voitures = []

    def ajouter_voiture(self, voiture):
        """Ajoute un véhicule à la liste du client."""
        self.voitures.append(voiture)

    def est_abonne(self):
        """Retourne True si le client a au moins un abonnement actif."""
        return any(a.actif for a in self.abonnements)

    def demander_service(self, service):
        """Demande un service particulier pour le client."""
        return f"Service demandé : {service}"
