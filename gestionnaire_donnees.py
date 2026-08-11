import json
import os
from produit import Produit
from client import Client
from commande import Commande

class GestionnaireDonnees:
    def __init__(self):
        self.fichiers = {
            "produits": "donnees/produits.json",
            "clients": "donnees/clients.json",
            "commandes": "donnees/commandes.json"
        }
        self.produits = {}
        self.clients = {}
        self.commandes = {}

    def charger_donnees(self):
        self.produits = self._charger_fichier("produits", Produit)
        self.clients = self._charger_fichier("clients", Client)
        self.commandes = self._charger_fichier("commandes", Commande)

    def _charger_fichier(self, cle, classe):
        chemin = self.fichiers[cle]
        if os.path.exists(chemin):
            with open(chemin, "r") as f:
                data = json.load(f)
                return {k: classe(**v) for k, v in data.items()}
        else:
            return {}

    def sauvegarder_donnees(self):
        self._sauvegarder_fichier("produits", self.produits)
        self._sauvegarder_fichier("clients", self.clients)
        self._sauvegarder_fichier("commandes", self.commandes)

    def _sauvegarder_fichier(self, cle, objets):
        chemin = self.fichiers[cle]
        with open(chemin, "w") as f:
            json.dump({k: obj.to_dict() for k, obj in objets.items()}, f, indent=4)
