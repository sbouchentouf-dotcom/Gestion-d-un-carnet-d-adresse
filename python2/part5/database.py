import sqlite3
import csv

class Database:

    def __init__(self):

        self.conn = sqlite3.connect("contacts.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            email TEXT UNIQUE,
            telephone TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
        """)

        self.conn.commit()

    # CONTACTS

    def ajouter_contact(self, nom, email, telephone):

        try:
            self.cursor.execute("""
            INSERT INTO contacts(nom,email,telephone)
            VALUES(?,?,?)
            """, (nom, email, telephone))

            self.conn.commit()

            return "Contact ajouté"

        except:
            return "Email déjà existant"

    def supprimer_contact(self, nom):

        self.cursor.execute("""
        DELETE FROM contacts
        WHERE nom=?
        """, (nom,))

        self.conn.commit()

        if self.cursor.rowcount > 0:
            return "Contact supprimé"
        else:
            return "Contact non trouvé"

    def afficher_contacts(self):

        self.cursor.execute("""
        SELECT nom,email,telephone
        FROM contacts
        ORDER BY nom
        """)

        return self.cursor.fetchall()

    # EXPORT CSV

    def exporter_csv(self):

        self.cursor.execute("""
        SELECT nom,email,telephone
        FROM contacts
        """)

        contacts = self.cursor.fetchall()

        with open(
            "contacts.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as f:

            writer = csv.writer(f)

            writer.writerow(
                ["Nom", "Email", "Telephone"]
            )

            writer.writerows(contacts)