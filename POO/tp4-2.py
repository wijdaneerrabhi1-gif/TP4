# ===========exercice1=====:
class personne :
    def __init__(self,nom,age) :
        self.nom = nom
        self.age = age
    def afficher_information(self) :
        print("le Nom :", self.nom)
        print("l'Age :", self.age)
    def setnom(self,nom):
        self.nom = nom
    def setAge(self,age) :
        self.age = age
    def getnom(self) :
        return self.nom
    def getAge(self) :
        return self.age

class employee(personne) :
    def __init__(self,nom,age,poste,salaire) :
        super().__init__(nom,age)
        self.poste = poste
        self.salaire = salaire
    def afficher_information(self) :
        print("le poste :", self.poste)
        print("le salaire :", self.salaire)
    def setposte(self,poste):
        self.poste = poste
    def setsalaire(self,salaire) :
        self.salaire = salaire
    def getposte(self) :
        return self.poste
    def getsalaire(self) :
        return self.salaire
