from tkinter import *
from tkinter import ttk
from tkinter import messagebox

from rdv import GestionRDV

agenda = GestionRDV()

fenetre = Tk()

fenetre.title("Gestion des Rendez-vous")

fenetre.geometry("600x500")

# ==================
# Date
# ==================

Label(
    fenetre,
    text="Date (JJ/MM/AAAA)"
).pack(pady=5)

date_entry = Entry(fenetre)

date_entry.pack()

# ==================
# Créneaux
# ==================

Label(
    fenetre,
    text="Choisir un créneau"
).pack(pady=10)

frame = Frame(fenetre)

frame.pack()

boutons = {}

heures = []

h = 8

while h < 18:

    heures.append(f"{h:02d}:00")
    heures.append(f"{h:02d}:30")

    h += 1


def reserver(creneau):

    date = date_entry.get()

    if date == "":

        messagebox.showwarning(
            "Erreur",
            "Entrer une date"
        )

        return

    if agenda.ajouter(date, creneau):

        boutons[creneau]["state"] = DISABLED

        messagebox.showinfo(
            "Succès",
            f"RDV réservé : {date} à {creneau}"
        )

        afficher_rdv()

    else:

        messagebox.showerror(
            "Erreur",
            "Créneau déjà réservé"
        )


ligne = 0
colonne = 0

for h in heures:

    b = Button(
        frame,
        text=h,
        width=10,
        command=lambda x=h: reserver(x)
    )

    b.grid(
        row=ligne,
        column=colonne,
        padx=5,
        pady=5
    )

    boutons[h] = b

    colonne += 1

    if colonne == 4:

        colonne = 0
        ligne += 1

# ==================
# Liste RDV
# ==================

Label(
    fenetre,
    text="Rendez-vous enregistrés"
).pack(pady=10)

liste = Listbox(
    fenetre,
    width=60,
    height=10
)

liste.pack()


def afficher_rdv():

    liste.delete(0, END)

    for date, heure in agenda.tous_les_rdv():

        liste.insert(
            END,
            f"{date} - {heure}"
        )


afficher_rdv()

fenetre.mainloop()