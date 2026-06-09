import sqlite3

class GestionRDV:

    def __init__(self):

        self.conn = sqlite3.connect("rdv.db")
        self.c = self.conn.cursor()

        self.c.execute("""
        CREATE TABLE IF NOT EXISTS rendez_vous(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            heure TEXT
        )
        """)

        self.conn.commit()

    def est_occupe(self, date, heure):

        self.c.execute(
            """
            SELECT * FROM rendez_vous
            WHERE date=? AND heure=?
            """,
            (date, heure)
        )

        return self.c.fetchone() is not None

    def ajouter(self, date, heure):

        if self.est_occupe(date, heure):
            return False

        self.c.execute(
            """
            INSERT INTO rendez_vous(date, heure)
            VALUES(?,?)
            """,
            (date, heure)
        )

        self.conn.commit()

        return True

    def tous_les_rdv(self):

        self.c.execute(
            """
            SELECT date, heure
            FROM rendez_vous
            ORDER BY date, heure
            """
        )

        return self.c.fetchall()