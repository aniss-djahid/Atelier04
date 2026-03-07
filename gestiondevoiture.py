class Employe:
    def __init__(self, numeroPermis, nom, prenom):
        self.numeroPermis = numeroPermis
        self.nom = nom
        self.prenom = prenom
        self.voitureService = None

    def afficherInformations(self):
        print("Employe :", self.nom, self.prenom)
        print("Permis :", self.numeroPermis)

        if self.voitureService == None:
            print("Aucune voiture")
        else:
            self.voitureService.afficherInformations()

    def affecterVoiture(self, voiture):
        if self.voitureService != None:
            print("Erreur : employe a deja une voiture")
        elif voiture.chauffeur != None:
            print("Erreur : voiture deja attribuee")
        else:
            self.voitureService = voiture
            voiture.chauffeur = self

    def retirerVoiture(self):
        if self.voitureService == None:
            print("Aucune voiture a retirer")
        else:
            self.voitureService.chauffeur = None
            self.voitureService = None

class Voiture:
    def __init__(self, matricule, annee, marque, kilometrage):
        self.matricule = matricule
        self.annee = annee
        self.marque = marque
        self.kilometrage = kilometrage
        self.chauffeur = None

    def afficherInformations(self):
        print("Voiture :", self.marque)
        print("Matricule :", self.matricule)
        print("Annee :", self.annee)
        print("Kilometrage :", self.kilometrage)

        if self.chauffeur == None:
            print("Aucun chauffeur")
        else:
            print("Chauffeur :", self.chauffeur.nom, self.chauffeur.prenom)

e1 = Employe("XXX11", "Aniss", "Djahid")
e2 = Employe("YYY22", "Leona", "Michelle")

v1 = Voiture("202516", 2025, "Mercedes", 2000)
v2 = Voiture("202616", 2026, "Honda", 3000)

e1.afficherInformations()
e2.afficherInformations()
v1.afficherInformations()
v2.afficherInformations()

e1.affecterVoiture(v1)
e2.affecterVoiture(v2)
e1.afficherInformations()
e2.afficherInformations()

e1.retirerVoiture()
e1.afficherInformations()
v1.afficherInformations()

e2.affecterVoiture(v1)