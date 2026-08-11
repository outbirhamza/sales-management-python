class Client:
    def __init__(self, id_client, nom, prenom, adresse, telephone, email):
        self.id_client = id_client
        self.nom = nom
        self.prenom = prenom
        self.adresse = adresse
        self.telephone = telephone
        self.email = email

    def afficher_details(self):
        print(f"{self.id_client} | {self.nom} {self.prenom} | {self.telephone} | {self.email}")

    def modifier_client(self):
        self.nom = input("Nouveau nom : ") or self.nom
        self.prenom = input("Nouveau prénom : ") or self.prenom
        self.adresse = input("Nouvelle adresse : ") or self.adresse
        self.telephone = input("Nouveau téléphone : ") or self.telephone
        self.email = input("Nouvel email : ") or self.email

    def to_dict(self):
        return {
            "id_client": self.id_client,
            "nom": self.nom,
            "prenom": self.prenom,
            "adresse": self.adresse,
            "telephone": self.telephone,
            "email": self.email
        }
