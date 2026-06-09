import hashlib

class Auth:

    def __init__(self):
        self.username = "souad"

        
        self.password_hash = hashlib.sha256(
            "souadsouad".encode()
        ).hexdigest()

    def verifier(self, username, password):

        password_hash = hashlib.sha256(
            password.encode()
        ).hexdigest()

        return (
            username == self.username
            and password_hash == self.password_hash
        )