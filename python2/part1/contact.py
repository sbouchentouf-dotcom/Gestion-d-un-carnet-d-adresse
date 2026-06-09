import re
class contact:
    def __init__(self, nom, email, num_tel):
        assert isinstance(nom, str) and len(nom)>0 
        assert isinstance(email, str) and "@" in email and "." in  email 
        assert isinstance(num_tel, str) and num_tel.isdigit() and len(num_tel)>=10

        self.nom=nom
        self.email=email
        self.num_tel=num_tel

    def __str__(self):
        return f"Nom : {self.nom}    ;;     Email : {self.email}    ;;    Numero de telephone : {self.num_tel}"
