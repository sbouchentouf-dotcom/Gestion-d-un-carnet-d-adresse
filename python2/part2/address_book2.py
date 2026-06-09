from contact2 import contact
import re
import os

class address_book:
    def __init__(self, fichier="contacts.txt"):
        self.fichier = fichier

        if not os.path.exists(self.fichier):
            open(self.fichier, "w").close()

    
    def email_valide(self, email):
        valide = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(valide, email)

    
    def telephone_valide(self, num_tel):
        return num_tel.isdigit() and len(num_tel) >= 8

   
    def existe_deja(self, email):
        with open(self.fichier, "r") as f:
            for ligne in f:
                data = ligne.strip().split(";")
                if len(data) == 3 and data[1] == email:
                    return True
        return False

    # Ajouter contact
    def ajouter(self, contact):

        if not self.email_valide(contact.email):
            print("Email invalide.")
        

        if not self.telephone_valide(contact.num_tel):
            print("Téléphone invalide.")
            

        if self.existe_deja(contact.email):
            print("Ce contact existe déjà.")
           

        with open(self.fichier, "a") as f:
            f.write(str(contact) + "\n")

        

    # Supprimer contact
    def supprimer(self, nom):
      contacts = []
      trouve = False

      with open(self.fichier, "r") as f:
        for ligne in f:
            data = ligne.strip().split(";")

            if len(data) == 3 and data[0].lower() == nom.lower():
                trouve = True
            else:
                contacts.append(ligne)

      with open(self.fichier, "w") as f:
        f.writelines(contacts)

      if trouve:
        print("Contact supprimé avec succès.")
      else:
        print("Contact non trouvé.")

        
    def display(self):

        with open(self.fichier, "r") as f:
            lignes = f.readlines()

        if not lignes:
            print("Aucun contact enregistré.")
            return

        print("\nListe des contacts :")

        for ligne in lignes:
            data = ligne.strip().split(";")

            if len(data) != 3:
              print("Format incorrect :", ligne)
              continue

            nom, email, num_tel = data

            print(f"Nom : {nom}")
            print(f"Email : {email}")
            print(f"Téléphone : {num_tel}")
            print("-" * 30)