from datetime import datetime

class Commande:
    def __init__(self, numero_commande, date, client_id, produits_commandes, total):
        self.numero_commande = numero_commande
        self.date = date 
        self.client_id = client_id
        self.produits_commandes = produits_commandes
        self.total = total

    def afficher_commande(self):
        print(f"Commande #{self.numero_commande} | Date: {self.date} | Client: {self.client_id}")
        print("Produits commandés :")
        for ref, qty in self.produits_commandes.items():
            print(f" - {ref} x {qty}")
        print(f"Total : {self.total:.2f} €")

    def to_dict(self):
        return {
            "numero_commande": self.numero_commande,
            "date": self.date,
            "client_id": self.client_id,
            "produits_commandes": self.produits_commandes,
            "total": self.total
        }
