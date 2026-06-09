from login import connexion_reussie
from tkinter import *
from tkinter import messagebox, simpledialog
from contact4 import contact
from address_book4 import address_book

carnet = address_book()
fenetre = Tk()
fenetre.title("Carnet d'adresses")
fenetre.geometry("350x400")

# ==========================
# Zone informations
# ==========================

frame_info = Frame(fenetre, bd=2, relief=GROOVE)
frame_info.pack(padx=10, pady=10, fill=X)

Label(frame_info, text="Nom :").grid(row=0, column=0, padx=5, pady=5)

entry_nom = Entry(frame_info, width=25)
entry_nom.grid(row=0, column=1, padx=5, pady=5)

Label(frame_info, text="Email :").grid(row=1, column=0, padx=5, pady=5)

entry_email = Entry(frame_info, width=25)
entry_email.grid(row=1, column=1, padx=5, pady=5)

Label(frame_info, text="Tel :").grid(row=2, column=0, padx=5, pady=5)

entry_tel = Entry(frame_info, width=25)
entry_tel.grid(row=2, column=1, padx=5, pady=5)

# ==========================
# Liste des contacts
# ==========================

frame_liste = Frame(fenetre)
frame_liste.pack(padx=10, pady=10, fill=BOTH, expand=True)

scrollbar = Scrollbar(frame_liste)

liste_contacts = Listbox(
    frame_liste,
    width=40,
    height=10,
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=liste_contacts.yview)

liste_contacts.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.pack(side=RIGHT, fill=Y)

# ==========================
# Fonctions
# ==========================

def afficher_contacts():

    liste_contacts.delete(0, END)

    contacts = carnet.lire_contacts()

    contacts.sort(key=lambda x: x[0].lower())

    for nom, email, tel in contacts:

           liste_contacts.insert(
              END,
              f"Nom: {nom} | Email: {email} | Tel: {tel}"
            )


def ajouter_contact():

    nom = entry_nom.get()
    email = entry_email.get()
    tel = entry_tel.get()

    if not nom or not email or not tel:

        messagebox.showwarning(
            "Attention",
            "Remplir tous les champs"
        )

        return

    c = contact(
        nom,
        email,
        tel
    )

    resultat = carnet.ajouter(c)

    messagebox.showinfo(
        "Information",
        resultat
    )

    entry_nom.delete(0, END)
    entry_email.delete(0, END)
    entry_tel.delete(0, END)

    afficher_contacts()


def supprimer_contact():

    selection = liste_contacts.curselection()

    if not selection:

        messagebox.showwarning(
            "Attention",
            "Sélectionnez un contact"
        )

        return

    ligne = liste_contacts.get(selection[0])

    nom = ligne.split("|")[0].strip()

    resultat = carnet.supprimer(nom)

    messagebox.showinfo(
        "Information",
        resultat
    )

    afficher_contacts()


# ==========================
# Boutons
# ==========================

frame_btn = Frame(fenetre)
frame_btn.pack(pady=10)

Button(
    frame_btn,
    text="Ajouter",
    width=10,
    command=ajouter_contact
).pack(side=LEFT, padx=5)

Button(
    frame_btn,
    text="Supprimer",
    width=10,
    command=supprimer_contact
).pack(side=LEFT, padx=5)

Button(
    frame_btn,
    text="Afficher",
    width=10,
    command=afficher_contacts
).pack(side=LEFT, padx=5)

afficher_contacts()

fenetre.mainloop()