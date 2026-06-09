from tkinter import *
from tkinter import simpledialog
from tkinter import messagebox

from login5 import connexion_reussie
from database import Database

if not connexion_reussie:
    exit()

db = Database()

fenetre = Tk()

fenetre.title("Gestion des contacts")
fenetre.geometry("700x500")

# ------------------
# Frame Haut
# ------------------

frame1 = Frame(fenetre)
frame1.pack(pady=10)

Label(
    frame1,
    text="Gestion des Contacts SQLite",
    font=("Arial", 16, "bold")
).pack()

# ------------------
# Frame Milieu
# ------------------

frame2 = Frame(fenetre)
frame2.pack(fill=BOTH, expand=True)

liste = Listbox(frame2, width=80)
liste.pack(fill=BOTH, expand=True)

# ------------------
# Fonctions
# ------------------

def afficher():

    liste.delete(0, END)

    contacts = db.afficher_contacts()

    for nom, email, tel in contacts:

        liste.insert(
            END,
            f"{nom} | {email} | {tel}"
        )

def ajouter():

    fen_ajout = Toplevel(fenetre)
    fen_ajout.title("Ajouter un contact")
    fen_ajout.geometry("300x200")

    Label(fen_ajout, text="Nom").pack(pady=5)
    entry_nom = Entry(fen_ajout)
    entry_nom.pack()

    Label(fen_ajout, text="Email").pack(pady=5)
    entry_email = Entry(fen_ajout)
    entry_email.pack()

    Label(fen_ajout, text="Téléphone").pack(pady=5)
    entry_tel = Entry(fen_ajout)
    entry_tel.pack()

    def valider():

        nom = entry_nom.get()
        email = entry_email.get()
        tel = entry_tel.get()

        if nom == "" or email == "" or tel == "":
            messagebox.showerror(
                "Erreur",
                "Tous les champs sont obligatoires"
            )
            return

        resultat = db.ajouter_contact(
            nom,
            email,
            tel
        )

        messagebox.showinfo(
            "Information",
            resultat
        )

        afficher()

        fen_ajout.destroy()

    Button(
        fen_ajout,
        text="Valider",
        command=valider
    ).pack(pady=10)

def supprimer():

    nom = simpledialog.askstring(
        "Suppression",
        "Nom du contact :"
    )

    if nom:

        resultat = db.supprimer_contact(
            nom
        )

        messagebox.showinfo(
            "Information",
            resultat
        )

        afficher()

def exporter():

    db.exporter_csv()

    messagebox.showinfo(
        "CSV",
        "Export terminé"
    )

# ------------------
# Frame Bas
# ------------------

frame3 = Frame(fenetre)
frame3.pack(pady=10)

Button(
    frame3,
    text="Ajouter",
    command=ajouter
).pack(side=LEFT, padx=10)

Button(
    frame3,
    text="Supprimer",
    command=supprimer
).pack(side=LEFT, padx=10)

Button(
    frame3,
    text="Afficher",
    command=afficher
).pack(side=LEFT, padx=10)

Button(
    frame3,
    text="Exporter CSV",
    command=exporter
).pack(side=LEFT, padx=10)

afficher()

fenetre.mainloop()