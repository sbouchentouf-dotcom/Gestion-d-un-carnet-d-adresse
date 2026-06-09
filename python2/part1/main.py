import re
from address_book import adress_book
from contact import contact

carnet = adress_book()
while True:
 
 print("1.Add contact")
 print("2.Remove contact")
 print("3.Display contact")
 print("4.Quit")
 choix=input("choix: ")
 if choix == "1":
    while True:
        nom=input("Nom: ")
        if not nom.split():
            print ("nom invalide")
        else:
            break
    while True:
        email=input("email: ")
        if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$',email):
            break
        else:
            print ("email invalide")
    while True:
        num_tel=input("numero de telephone :")
        if not num_tel.isdigit and num_tel<10:
            print ("numero de telephone invalide")
        else:
            break
    c =contact (nom, email, num_tel)
    carnet.ajouter(c)
    print("Contact ajouté ")

 elif choix == "2":
    nom = input("Nom du contact à supprimer: ")
    carnet.supprimer(nom)
    

    
 elif choix == "3":
    carnet.display()


 elif choix == "4":
    print("Au revoir")

 else:
    print("Choix invalide")








