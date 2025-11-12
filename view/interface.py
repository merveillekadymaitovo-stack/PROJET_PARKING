"""
Module interface
================

Interface graphique Tkinter du projet DreamPark.
"""

class Interface:
    """
    Représente la vue utilisateur de l’application.

    Méthodes
    ---------
    afficher_menu():
        Affiche le menu principal.
    afficher_places():
        Affiche le nombre de places disponibles.
    afficher_message(texte):
        Affiche un message à l’écran.
    """

    def afficher_menu(self):
        """Affiche le menu principal de l’application."""
        pass

    def afficher_places(self):
        """Affiche les places disponibles à l’écran."""
        pass

    def afficher_message(self, texte):
        """Affiche un message d’information ou d’erreur."""
        pass
