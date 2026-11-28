"""BiblioTech : mini gestion de bibliothèque (support de la démo GitHub Projects)."""

class Bibliotheque:
    def __init__(self):
        self.livres = {}

    def ajouter(self, isbn, titre, auteur):
        self.livres[isbn] = {"titre": titre, "auteur": auteur, "disponible": True}

    def rechercher(self, mot):
        """Issue « Recherche de livres » : à implémenter en direct."""
        raise NotImplementedError

    def emprunter(self, isbn):
        """Issue « Gestion des emprunts » : à implémenter en direct."""
        raise NotImplementedError
