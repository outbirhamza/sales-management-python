from gestionnaire_donnees import GestionnaireDonnees
from produit import Produit
from client import Client
from commande import Commande
def menu_principal():
    gestionnaire = GestionnaireDonnees()
    gestionnaire.charger_donnees()

    while True:
        print("\n--- Menu Principal ---")
        print("1. Gérer les produits")
        print("2. Gérer les clients")
        print("3. Gérer les commandes")
        print("4. Sauvegarder et quitter")
        choix = input("Choisissez une option : ")

        if choix == "1":
            menu_produits(gestionnaire)
        elif choix == "2":
            menu_clients(gestionnaire)
        elif choix == "3":
            menu_commandes(gestionnaire)
        elif choix == "4":
            gestionnaire.sauvegarder_donnees()
            print("Données sauvegardées. Au revoir !")
            break
        else:
            print("Choix invalide.")


def menu_produits(gestionnaire):
    while True:
        print("\n--- Menu Produits ---")
        print("1. Ajouter un produit")
        print("2. Modifier un produit")
        print("3. Supprimer un produit")
        print("4. Afficher tous les produits")
        print("5. Rechercher un produit")
        print("6. Retour au menu principal")
        choix = input("Choisissez une option : ")

        if choix == "1":
            ref = input("Référence : ")
            if ref in gestionnaire.produits:
                print("Produit déjà existant.")
                continue
            nom = input("Nom : ")
            prix = float(input("Prix unitaire : "))
            stock = int(input("Stock : "))
            from produit import Produit
            gestionnaire.produits[ref] = Produit(ref, nom, prix, stock)
            print("Produit ajouté.")

        elif choix == "2":
            ref = input("Référence du produit à modifier : ")
            if ref not in gestionnaire.produits:
                print("Produit introuvable.")
                continue
            produit = gestionnaire.produits[ref]
            nom = input(f"Nom ({produit.nom}) : ") or produit.nom
            prix = input(f"Prix ({produit.prix_unitaire}) : ")
            stock = input(f"Stock ({produit.stock}) : ")
            produit.modifier_produit(nom, float(prix) if prix else None, int(stock) if stock else None)
            print("Produit modifié.")

        elif choix == "3":
            ref = input("Référence du produit à supprimer : ")
            if ref in gestionnaire.produits:
                del gestionnaire.produits[ref]
                print("Produit supprimé.")
            else:
                print("Produit introuvable.")

        elif choix == "4":
            if not gestionnaire.produits:
                print("Aucun produit.")
            else:
                for p in gestionnaire.produits.values():
                    p.afficher_details()

        elif choix == "5":
            ref = input("Référence à rechercher : ")
            produit = gestionnaire.produits.get(ref)
            if produit:
                produit.afficher_details()
            else:
                print("Produit non trouvé.")

        elif choix == "6":
            break
        else:
            print("Choix invalide.")

def menu_clients(gestionnaire):
    while True:
        print("\n--- Menu Clients ---")
        print("1. Ajouter un client")
        print("2. Modifier un client")
        print("3. Supprimer un client")
        print("4. Afficher tous les clients")
        print("5. Retour au menu principal")
        choix = input("Choisissez une option : ")

        if choix == "1":
            id_client = input("ID client : ")
            if id_client in gestionnaire.clients:
                print("Ce client existe déjà.")
                continue
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            adresse = input("Adresse : ")
            telephone = input("Téléphone : ")
            email = input("Email : ")
            client = Client(id_client, nom, prenom, adresse, telephone, email)
            gestionnaire.clients[id_client] = client
            print("Client ajouté.")

        elif choix == "2":
            id_client = input("ID du client à modifier : ")
            client = gestionnaire.clients.get(id_client)
            if client:
                client.modifier_client()
                print("Client modifié.")
            else:
                print("Client introuvable.")

        elif choix == "3":
            id_client = input("ID du client à supprimer : ")
            if id_client in gestionnaire.clients:
                if any(cmd.client_id == id_client for cmd in gestionnaire.commandes.values()):
                    print("Impossible : le client a des commandes.")
                else:
                    del gestionnaire.clients[id_client]
                    print("Client supprimé.")
            else:
                print("Client introuvable.")

        elif choix == "4":
            for client in gestionnaire.clients.values():
                client.afficher_details()

        elif choix == "5":
            break
        else:
            print("Choix invalide.")

def menu_commandes(gestionnaire):
    while True:
        print("\n--- Menu Commandes ---")
        print("1. Ajouter une commande")
        print("2. Afficher toutes les commandes")
        print("3. Retour au menu principal")
        choix = input("Choisissez une option : ")

        if choix == "1":
            numero = input("Numéro de commande : ")
            if numero in gestionnaire.commandes:
                print("Commande existe déjà.")
                continue

            client_id = input("ID client : ")
            if client_id not in gestionnaire.clients:
                print("Client introuvable.")
                continue

            produits_commandes = {}
            total = 0
            while True:
                ref = input("Référence produit (ou 'fin') : ")
                if ref.lower() == "fin":
                    break
                if ref not in gestionnaire.produits:
                    print("Produit introuvable.")
                    continue
                try:
                    quantite = int(input("Quantité : "))
                    produit = gestionnaire.produits[ref]
                    if produit.stock < quantite:
                        print("Stock insuffisant.")
                        continue
                    produit.stock -= quantite
                    produits_commandes[ref] = quantite
                    total += produit.prix_unitaire * quantite
                except ValueError:
                    print("Entrée invalide.")

            date = datetime.now().strftime("%Y-%m-%d")
            commande = Commande(numero, date, client_id, produits_commandes, total)
            gestionnaire.commandes[numero] = commande
            print("Commande ajoutée.")

        elif choix == "2":
            for commande in gestionnaire.commandes.values():
                commande.afficher_commande()

        elif choix == "3":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu_principal()
