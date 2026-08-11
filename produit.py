class Produit:
    def __init__(self, reference, nom, prix_unitaire, stock):
        self.reference = reference
        self.nom = nom
        self.prix_unitaire = float(prix_unitaire)
        self.stock = int(stock)

    def afficher_details(self):
        print(f"{self.reference} | {self.nom} | {self.prix_unitaire} € | Stock: {self.stock}")

    def modifier_produit(self, nom=None, prix_unitaire=None, stock=None):
        if nom:
            self.nom = nom
        if prix_unitaire is not None:
            self.prix_unitaire = float(prix_unitaire)
        if stock is not None:
            self.stock = int(stock)

    def to_dict(self):
        return {
            "reference": self.reference,
            "nom": self.nom,
            "prix_unitaire": self.prix_unitaire,
            "stock": self.stock
        }
