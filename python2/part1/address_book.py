import re
from contact import contact
class adress_book :
    
    def __init__(self):
        self.contacts = []
        
    def ajouter(self,contact):
        self.contacts.append(contact)
    def supprimer(self,nom):
          for c in self.contacts:
            if c.nom == nom:
                self.contacts.remove(c)
                print("Contact supprimé ")
            else: return print("Contact non trouvé")
    def display(self):
        if not self.contacts: 
         print("Le carnet de contacts est vide.")  
        else:
            for c in self.contacts:
             print(c)

