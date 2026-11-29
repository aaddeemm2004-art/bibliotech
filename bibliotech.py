"""BiblioTech : mini gestion de bibliotheque (demo GitHub Projects)."""

class Bibliotheque:
    def __init__(self):
        self.livres = {}

    def ajouter(self, isbn, titre, auteur):
        self.livres[isbn] = {"titre": titre, "auteur": auteur, "disponible": True}

    def rechercher(self, mot):
        mot = mot.lower()
        return [l for l in self.livres.values()
                if mot in l["titre"].lower() or mot in l["auteur"].lower()]

    def emprunter(self, isbn):
        if not self.livres[isbn]["disponible"]:
            raise ValueError("deja emprunte")
        self.livres[isbn]["disponible"] = False