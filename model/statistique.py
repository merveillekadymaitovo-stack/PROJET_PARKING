"""
Module statistique
==================

Ce module définit la classe :class:`Statistique`, utilisée pour analyser
et produire des rapports sur l’activité du parking **DreamPark**.

Il permet d’extraire des informations utiles à partir de l’historique
des entrées/sorties et d’évaluer la performance du service :
  - taux d’occupation moyen ;
  - nombre de véhicules traités par jour ;
  - statistiques par type d’abonnement ;
  - services les plus utilisés.

Ce module intervient dans la **partie 3** du projet (étude du marché et fidélisation).
"""

class Statistique:
    """
    Classe Statistique
    ==================

    Gère le calcul et l’édition des rapports statistiques du parking DreamPark.

    **Contexte d’utilisation :**
    -----------------------------
    Le système conserve un historique de toutes les actions liées aux véhicules.
    La classe :class:`Statistique` exploite ces données pour fournir des indicateurs
    d’activité et de performance.

    Attributs
    ----------
    historique : list[dict]
        Liste des événements (immatriculation, action, date, service...).

    Méthodes
    ---------
    taux_occupation(total_places: int) -> float
        Calcule le pourcentage moyen d’occupation du parking.
    nb_vehicules_jour(date: str) -> int
        Retourne le nombre de véhicules enregistrés un jour donné.
    services_populaires() -> dict
        Renvoie les services les plus utilisés par les clients.
    generer_rapport() -> str
        Crée un résumé textuel des statistiques calculées.

    Exemple
    --------
    >>> s = Statistique()
    >>> s.historique = [
    ...     {"immatriculation": "AB-123-CD", "action": "entrée", "date": "2025-01-10"},
    ...     {"immatriculation": "AB-123-CD", "action": "sortie", "date": "2025-01-10"},
    ... ]
    >>> s.nb_vehicules_jour("2025-01-10")
    1
    """

    def __init__(self):
        """Initialise un objet Statistique vide."""
        self.historique = []

    def taux_occupation(self, total_places):
        """Retourne un taux d’occupation fictif à partir de l’historique."""
        if not self.historique or total_places <= 0:
            return 0.0
        return min(100.0, (len(self.historique) / total_places) * 10)

    def nb_vehicules_jour(self, date):
        """Compte le nombre de véhicules passés à une date donnée."""
        return len({h["immatriculation"] for h in self.historique if h["date"] == date})

    def services_populaires(self):
        """Retourne un dictionnaire des services les plus utilisés."""
        services = {}
        for h in self.historique:
            service = h.get("service")
            if service:
                services[service] = services.get(service, 0) + 1
        return services

    def generer_rapport(self):
        """Crée un rapport texte des statistiques du parking."""
        rapport = "=== Rapport DreamPark ===\n"
        rapport += f"Nombre total d’événements : {len(self.historique)}\n"
        rapport += f"Services utilisés : {list(self.services_populaires().keys())}\n"
        return rapport
