from tkinter import *
from tkinter import messagebox

from auth import Auth

auth = Auth()

connexion_reussie = False

def se_connecter():

    global connexion_reussie

    username = entry_user.get()
    password = entry_password.get()

    if auth.verifier(username, password):

        connexion_reussie = True

        messagebox.showinfo(
            "Connexion",
            "Connexion réussie"
        )

        fenetre.destroy()

    else:

        messagebox.showerror(
            "Erreur",
            "Nom d'utilisateur ou mot de passe incorrect"
        )


fenetre = Tk()
fenetre.title("Authentification")
fenetre.geometry("350x200")

Label(
    fenetre,
    text="Connexion Administrateur",
    font=("Arial", 14, "bold")
).pack(pady=10)

Label(fenetre, text="Nom d'utilisateur").pack()

entry_user = Entry(fenetre)
entry_user.pack()

Label(fenetre, text="Mot de passe").pack()

entry_password = Entry(fenetre, show="*")
entry_password.pack()

Button(
    fenetre,
    text="Se connecter",
    command=se_connecter
).pack(pady=10)

fenetre.mainloop()