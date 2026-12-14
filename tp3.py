#============exercice1:

# liste = [17, 38, 10, 25, 72]
# 1. Trier et afficher la liste
# liste.sort()
# print(liste)

# 2. Ajouter l'element 12
# liste.append(12)
# print(liste)

# 3. Renverser et afficher la liste
# liste.reverse()
# print(liste)

# 4. Afficher l'indice de l'element 17
# print(liste.index(17))

# 5. Enlever l'element 38
# liste.remove(38)
# print(liste)

# 6. Afficher la sous-liste du 2e au 3e element
# print(liste[1:3])

# 7. Afficher du debut au 2e element
# print(liste[:2])

# 8. Afficher du 3e element a la fin
# print(liste[2:])

# 9. Afficher la liste complete
# print(liste[:])

# 10. Afficher le dernier element avec un index negatif
# print(liste[-1])

#============exercice3:
# liste=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# somme = 0
#
# for x in liste:
#     somme = somme + x
#
# print(somme)


#============exercice5:
# def calculemoyenne(liste):
#     somme = 0
#     for x in liste:
#         somme = somme + x
#     return somme / len(liste)
#
# liste = [1, 2, 3, 4]
# print(calculemoyenne(liste))



#============exercice6:
# def calculer_factorielle(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact = fact * i
#     return fact
#
# print(calculer_factorielle(5))

#============exercice7:

# def compter_mots(chaine):
#     mots = chaine.split()
#     return len(mots)
#
# print(compter_mots("Bonjour wijdane errabhi"))


#============exercice8:

# def convertir_devises(montant,taux):
#     return montant * taux
#
# print(convertir_devises(10, 10))

#============exercice9:




#============exercice10:
# def compter_lettres(chaine):
#     dictionnaire = {}
#     chaine = chaine.lower()
#
#     for lettre in chaine:
#         if lettre.isalpha():
#             if lettre in dictionnaire:
#                 dictionnaire[lettre] += 1
#             else:
#                 dictionnaire[lettre] = 1
#
#     return dictionnaire
#
# print(compter_lettres("Hello, World!"))


# #============exercice11:
# def compter_voyelles_consonnes(chaine):
#     voyelles = 0
#     consonnes = 0
#
#     for lettre in chaine.lower():
#         if lettre.isalpha():
#             if lettre in "aeiou":
#                 voyelles += 1
#             else:
#                 consonnes += 1
#
#     return voyelles, consonnes
#
# print(compter_voyelles_consonnes("Bonjour s'est wijdane"))