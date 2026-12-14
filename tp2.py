#===================exercice1:
# print("---------Boucle 0----------")
# for i in range(4):
#     print(i)
#du 0 à 3
#
# print("---------Boucle 1----------")
# for i in range(0,4):
#     print(i)
#du 0 à 3
#
# print("---------Boucle 2----------")
# for i in range(0,4,1):
#     print(i)
#du 0 à 3 juste 1 pas
#
# print("---------Boucle 3----------")
# for i in range(0,4,2):
#     print(i)
# du 0 à 3 avec 2 pas : 0 2
#
# print("---------Boucle 4----------")
# i = 5
# for i in range(0,4,2):
#     print(i)
#
#
# print("---------Boucle 5----------")
# for i in range(0,4,2):
#     i = i + 3
#     print(i)
# du 0 à 3 avec 2 pas  et ajouter 3 : 3 5


#===================exercice2:
# def ajouter(a,b):
#     return a+b
# def diviser(a,b):
#     return a/b
# def soustraire(a,b):
#     return a-b
# def multiplier(a,b):
#     return a*b
# while (True):
#     print("=====calculatrice====")
#     print("1. Addition")
#     print("2. Division")
#     print("3. Multiplication")
#     print("4. Soustraction")
#     print("5. Quitter")
#
#     a = float(input("Donner le premier nombre : "))
#     b = float(input("Donner le deuxième nombre : "))
#
#     choix=int(input("Choix :"))
#     if choix==1:
#         print(ajouter(a,b))
#     elif choix==2:
#         print(diviser(a,b))
#     elif choix==3:
#         print(multiplier(a,b))
#     elif choix==4:
#         print(soustraire(a,b))
#     else:
#         break


#===================exercice3:
# liste = ["A", "B", "C", "D"]
#
# def ajouter():
#     nom = input("saisir Nom du stagiaire : ")
#     liste.append(nom)
# def afficher():
#     for x in liste:
#         print(x)
# def supprimer():
#     nom = input(" saisir le Nom à supprimer : ")
#     if nom in liste:
#         liste.remove(nom)
# def modifier():
#     nom = input("saisir le Nom du stagiaire : ")
#     if nom in liste:
#         nouveaunom=input("saisir le nouveau Nom du stagiaire : ")
#         liste[liste.index(nom)] = nouveaunom
#
# while (True):
#         print("=====menu====")
#         print("1. ajouter")
#         print("2. afficher")
#         print("3. supprimer")
#         print("4. modifier")
#         choix = int(input("Votre choix : "))
#         if choix == 1:
#             ajouter()
#         elif choix == 2:
#             afficher()
#         elif choix == 3:
#             supprimer()
#         elif choix == 4:
#             modifier()

