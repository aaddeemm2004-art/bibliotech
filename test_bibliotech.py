import unittest
from bibliotech import Bibliotheque

class TestBibliotheque(unittest.TestCase):
    def setUp(self):
        self.b = Bibliotheque()
        self.b.ajouter("1", "Réseaux informatiques", "Tanenbaum")
        self.b.ajouter("2", "Le Cloud Computing", "Dupont")

    def test_ajouter(self):
        self.assertEqual(len(self.b.livres), 2)

    def test_rechercher(self):
        res = self.b.rechercher("cloud")
        self.assertEqual([l["titre"] for l in res], ["Le Cloud Computing"])

    def test_emprunter(self):
        self.b.emprunter("1")
        self.assertFalse(self.b.livres["1"]["disponible"])
        with self.assertRaises(ValueError):
            self.b.emprunter("1")

if __name__ == "__main__":
    unittest.main()
