import os
import re
class address_book:
    def __init__(self, fichier="contacts.txt"):
        self.fichier = fichier

        if not os.path.exists(self.fichier):
            open(self.fichier, "w").close()

    def email_valide(self, email):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, email)

    def telephone_valide(self, num_tel):
        return num_tel.isdigit() and len(num_tel) >= 8

    def existe_deja(self, email):
        with open(self.fichier, "r") as f:
            for ligne in f:
                data = ligne.strip().split(";")
                if len(data) == 3 and data[1] == email:
                    return True
        return False

    def ajouter(self, c):

        if not self.email_valide(c.email):
            return "Email invalide"

        if not self.telephone_valide(c.num_tel):
            return "Téléphone invalide"

        if self.existe_deja(c.email):
            return "Contact déjà existant"

        with open(self.fichier, "a") as f:
            f.write(str(c) + "\n")

        return "Contact ajouté"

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
            return "Contact supprimé"
        else:
            return "Contact non trouvé"

    def lire_contacts(self):
        liste = []

        with open(self.fichier, "r") as f:
            for ligne in f:
                data = ligne.strip().split(";")

                if len(data) == 3:
                    liste.append(data)

        return sorted(liste, key=lambda x: x[0].lower())