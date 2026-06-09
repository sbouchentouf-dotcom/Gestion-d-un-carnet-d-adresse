from flask import Flask, render_template, request, redirect, session
import sqlite3
import hashlib
import smtplib
from email.mime.text import MIMEText
import pywhatkit

app = Flask(__name__)
app.secret_key = "secret123"
# Création de la base
def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()

def init_db():

    conn = sqlite3.connect("contacts.db")

    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS contacts(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       nom TEXT,
       email TEXT,
       telephone TEXT,
       categorie TEXT,
       adresse TEXT,
       fonction TEXT,
       entreprise TEXT
    )
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS admins(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()



@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = hash_password(
            request.form["password"]
        )

        conn = sqlite3.connect("contacts.db")
        c = conn.cursor()

        try:

            c.execute("""
            INSERT INTO admins
            (username,email,password)
            VALUES(?,?,?)
            """, (username, email, password))

            conn.commit()

            conn.close()

            return redirect("/login")

        except:

            conn.close()

            return "Utilisateur déjà existant"

    return render_template(
        "register.html"
    )
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = hash_password(
            request.form["password"]
        )

        conn = sqlite3.connect("contacts.db")
        c = conn.cursor()

        c.execute("""
        SELECT *
        FROM admins
        WHERE username=?
        AND password=?
        """, (username, password))

        admin = c.fetchone()

        conn.close()

        if admin:

            session["admin"] = username

            return redirect("/")

        else:

            return "Nom d'utilisateur ou mot de passe incorrect"

    return render_template(
        "login.html"
    )
@app.route("/logout")
def logout():

    session.pop("admin", None)

    return redirect("/login")
@app.route("/")
def index():
    if "admin" not in session:
        return redirect("/login")
    
    conn = sqlite3.connect("contacts.db")

    c = conn.cursor()

    c.execute("""
    SELECT * FROM contacts
    ORDER BY nom
    """)

    contacts = c.fetchall()

    conn.close()

    return render_template(
        "index.html",
        contacts=contacts
    )

# Ajouter

@app.route("/ajouter", methods=["GET", "POST"])
def ajouter():
    if "admin" not in session:
        return redirect("/login")
    

    if request.method == "POST":

        nom = request.form["nom"]
        email = request.form["email"]
        telephone = request.form["telephone"]
        categorie = request.form["categorie"]
        adresse = request.form["adresse"]
        fonction = request.form["fonction"]
        entreprise = request.form["entreprise"]

        conn = sqlite3.connect("contacts.db")

        c = conn.cursor()

        c.execute("""
        INSERT INTO contacts
        (nom,email,telephone,categorie,adresse,fonction,entreprise)
        VALUES(?,?,?)
        """, (nom, email, telephone, categorie, adresse, fonction, entreprise))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("ajouter.html")

# Supprimer

@app.route("/supprimer/<int:id>")
def supprimer(id):
    if "admin" not in session:
        return redirect("/login")
    

    conn = sqlite3.connect("contacts.db")

    c = conn.cursor()

    c.execute("""
    DELETE FROM contacts
    WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect("/")

# Modifier

@app.route("/modifier/<int:id>", methods=["GET", "POST"])
def modifier(id):
    if "admin" not in session:
        return redirect("/login")
    

    conn = sqlite3.connect("contacts.db")

    c = conn.cursor()

    if request.method == "POST":

        nom = request.form["nom"]
        email = request.form["email"]
        telephone = request.form["telephone"]
        categorie = request.form["categorie"]
        adresse = request.form["adresse"]
        fonction = request.form["fonction"]
        entreprise = request.form["entreprise"]
        c.execute("""
        UPDATE contacts
        SET nom=?,
            email=?,
            telephone=?,
            categorie=?,
            adresse=?,
            fonction=?,
            entreprise=?     
        WHERE id=?
        """, (nom, email, telephone,categorie, adresse, fonction, entreprise, id))

        conn.commit()
        conn.close()

        return redirect("/")

    c.execute("""
    SELECT * FROM contacts
    WHERE id=?
    """, (id,))

    contact = c.fetchone()

    conn.close()

    return render_template(
        "modifier.html",
        contact=contact
    )

# Recherche

@app.route("/recherche")
def recherche():
    if "admin" not in session:
        return redirect("/login")
    

    mot = request.args.get("mot", "")

    conn = sqlite3.connect("contacts.db")

    c = conn.cursor()

    c.execute("""
    SELECT *
    FROM contacts
    WHERE nom LIKE ?
    """, ('%' + mot + '%',))

    contacts = c.fetchall()

    conn.close()

    return render_template(
        "index.html",
        contacts=contacts
    )


@app.route("/email/<int:id>")
def email_contact(id):

    conn = sqlite3.connect("contacts.db")
    c = conn.cursor()

    c.execute(
        "SELECT * FROM contacts WHERE id=?",
        (id,)
    )

    contact = c.fetchone()

    conn.close()

    envoyer_email(
        contact[2],
        "Confirmation",
        "Bonjour, votre rendez-vous est confirmé."
    )

    return redirect("/")
def envoyer_email(destinataire, sujet, message):
    if "admin" not in session:
        return redirect("/login")
    

    expediteur = "souadbouchentouf0@gmail.com"
    mot_de_passe = "xcvu jtzg ykwo uwqk"

    msg = MIMEText(message)

    msg["Subject"] = sujet
    msg["From"] = expediteur
    msg["To"] = destinataire

    serveur = smtplib.SMTP("smtp.gmail.com", 587)

    serveur.starttls()
    print("Email :", expediteur)
    print("Mot de passe défini :", len(mot_de_passe))

    serveur.login(
        expediteur,
        mot_de_passe
    )

    serveur.send_message(msg)

    serveur.quit()
@app.route("/whatsapp/<int:id>")
def whatsapp_contact(id):

    if "admin" not in session:
        return redirect("/login")

    conn = sqlite3.connect("contacts.db")
    c = conn.cursor()

    c.execute(
        "SELECT * FROM contacts WHERE id=?",
        (id,)
    )

    contact = c.fetchone()

    conn.close()

    envoyer_whatsapp(contact[3])

    return redirect("/")

def envoyer_whatsapp(numero):
    if "admin" not in session:
        return redirect("/login")
    

    pywhatkit.sendwhatmsg_instantly(
        numero,
        "Bonjour, votre rendez-vous est confirmé."
    )


if __name__ == "__main__":
    app.run(debug=True)