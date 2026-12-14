#============exercice1:

import json


etudiants = []

def ajouter_etudiant():
    cne =input("CNE : ")
    if etudiants == []:
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        filiere = input("Filière : ")

        etudiant = {
            "CNE": cne,
            "Nom": nom,
            "Prénom": prenom,
            "Filière": filiere,
            "Notes": []
        }

        etudiants.append(etudiant)
        print("Étudiant ajouté avec succès")


def afficher_etudiants():
    for e in etudiants:
        print(e)


def rechercher_etudiant():
    cne=input("CNE : ")
    for e in etudiants:
        if e["CNE"] == cne:
            print(e)
        else:
            print("étudiant introuvable")
            return

def ajouter_notes():
        cne = input("CNE : ")
        if etudiants==cne:
            nbr=int(input("nbr de notes : "))
            for i in range(nbr):
                note = float(input("Note : "))
                if 0 <= note <= 20:
                    e["Notes"].append(note)
                else:
                    print("Note invalide")
        else:
            print("Étudiant introuvable")

def calculer_moyenne(e):
    if len(e["Notes"]) == 0:
        print("Aucune note")
    else:
        moyenne = sum(e["Notes"]) / len(e["Notes"])
        print("Moyenne :", moyenne)


def afficher_resultats():
    for e in etudiants:
        moyenne=calcule_moyenne()
        if moyenne == None:
            print(["Nom"], "Non évalué")
        elif moyenne >= 10:
            print(["Nom"], moyenne, "Admis")
        else:
            print(["Nom"], moyenne, "Non admis")

def supprimer_etudiant():
    cne = input("CNE à supprimer : ")

    for e in etudiants:
        if e["CNE"] == cne:
            confirmation = input("Confirmer (oui/non) : ")

            if confirmation == "oui":
                etudiants.remove(e)
                print("Étudiant supprimé")

            return

    print("Étudiant introuvable")

while True:
    print("===== GESTION DES ETUDIANTS =====")
    print("1. Ajouter un étudiant")
    print("2. Afficher tous les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Ajouter les notes")
    print("5. Calculer la moyenne")
    print("6. Afficher les résultats")
    print("7. Supprimer un étudiant")
    print("8. Quitter")

    choix = input("Votre choix : ")
    if choix == "1":
        ajouter_etudiant()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        rechercher_etudiant()
    elif choix == "4":
        ajouter_notes()
    elif choix == "5":
        for e in etudiants:
            print(e["Nom"], calcule_moyenne())
    elif choix == "6":
        afficher_resultats()
    elif choix == "7":
        supprimer_etudiant()
    else:
        break


