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
