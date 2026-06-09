from tkinter import *
from tkinter import messagebox

from auth5 import Auth

auth = Auth()

connexion_reussie = False

def connecter():

    global connexion_reussie

    username = entry_user.get()
    password = entry_pass.get()

    if auth.verifier(username, password):

        connexion_reussie = True

        messagebox.showinfo(
            "Succès",
            "Connexion réussie"
        )

        fen.destroy()

    else:

        messagebox.showerror(
            "Erreur",
            "Identifiants incorrects"
        )


fen = Tk()

fen.title("Connexion")
fen.geometry("300x200")

Label(
    fen,
    text="Connexion Administrateur",
    font=("Arial", 12, "bold")
).pack(pady=10)

Label(fen, text="Utilisateur").pack()

entry_user = Entry(fen)
entry_user.pack()

Label(fen, text="Mot de passe").pack()

entry_pass = Entry(fen, show="*")
entry_pass.pack()

Button(
    fen,
    text="Connexion",
    command=connecter
).pack(pady=10)

fen.mainloop()