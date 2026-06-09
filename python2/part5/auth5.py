import hashlib
from database import Database

class Auth:

    def __init__(self):

        self.db = Database()

        mdp = hashlib.sha256(
            "souadsouad".encode()
        ).hexdigest()

        self.db.cursor.execute("""
        INSERT OR IGNORE INTO admins(username,password)
        VALUES(?,?)
        """, ("souad", mdp))

        self.db.conn.commit()

    def verifier(self, username, password):

        mdp_hash = hashlib.sha256(
            password.encode()
        ).hexdigest()

        self.db.cursor.execute("""
        SELECT *
        FROM admins
        WHERE username=? AND password=?
        """, (username, mdp_hash))

        return self.db.cursor.fetchone() is not None