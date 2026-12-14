#===========exercice1:
# nom=str(input("wijdane"))
# print(nom)
# nom=str(input("saisir votre prénom: "))
# age=int(input("saisir votre age:"))
# nbr=int(input("saisir votre nombre:"))
# if nbr % 2== 0:
#     print("le nombre saisie est pair")
# else :
#     print("le nombre saisie est impair")

# nbr=int(input("saisir votre nombre:"))
# for i in range(11):
    # print(f"{nbr}*{i}={nbr*i}")

# a=float(input("saisir a= "))
# b=float(input("saisir b= "))
# if a != 0:
#     x = -b / a
#     print("La solution est :", x)
# else:
#     print("aucune solution")

# import math
# a=float(input("saisir a= "))
# b=float(input("saisir b= "))
# c=float(input("saisir c= "))
# delta=b*b-4*a*c
# if delta>0:
#     x1=(-b-math.sqrt(delta))/(2*a)
#     x2=(-b+math.sqrt(delta))/(2*a)
#     print("les deux solutions sont :", x1, "et", x2)
# elif delta==0:
#     x=-b/(2*a)
#     print("unique solutions :", x)
# else:
#     print(aucune solution)

#=============exercice2:

# for i in range(1, 11):
#     print(i)
#
#
# for i in range(1, 11):
#     print("10 *", i, "=", 10 * i)
#
#
# for i in range(10, 0, -1):
#     print(i)
#
# for i in range(1, 11):
#     if i == 5:
#         break
#     print(i)

# for i in range(1, 11):
#     if i == 5:
#         continue
#     print(i)

#
# a = 0
# b = 10
#
# while a < b:
#     print(a)
#     a = a + 1
#
# while b != 0:
#     b = b - 1
#     if b % 2 != 0:
#         print(b)


#===========exercice3:

# temperature=int("saisir la température de l'eau: ")
# if temperature=<0:
#     print("C’est de la glace")
# elif temperature<100 :
#     print("c'est du liquide")
# else :
#     print("c'est de la vapeur")

#===========exercice4:

# import math
# r = float(input("saisir le rayon : "))
# volum = (4/3) * math.pi * r**3
# print("Le volume de la sphere est :", volum)

#===========exercice5:
# for i in range(1,10):
#     print(i,"*" * i)

# for i in range(5):
#     print("*****")


# for i in range(9,0,-1):
#     print(i,"*" * i)


#===========exercice6:
# table=["AAA","BBB","CCC"]
# for x in table:
#     print(x)


# for x in range(0,6,2):
#     x = x + 3
#     print(x)

#===========exercice7:

# table = ["Ananas", "Apple", "Kiwi","Strawberry"]
#1- Afficher les éléments de la liste
# for x in table:
#     print(x)

#2- Ajouter l’élément Banane à cette liste
# table.append("Banane")
# print(table)

#3- Supprimer le dernier élément de la liste
# table.pop()
# print(table)


#4- Afficher le premier élément de la liste
# print(table[0])

#5- Supprimer le 2ème élément de la liste
# table.pop(1)
# print(table)



#===========exercice8:
# table = ("France", "Espagne", "Maroc")
#
# print("----------Display items---------------")
# #1- Afficher les éléments de la liste
# for x in table:
#      print(x)
#
# print("----------Add item---------------")
# #2- Ajouter l’élément USA à cette liste
# table = table + ("USA",)
# print(table)
#
# print("-----------Remove item--------------")
# #3- Supprimer le dernier élément de la liste
# table = table[:-1]
# print(table)
#
# print("------------Display the first item-------------")
# #4- Afficher le premier élément de la liste
# print(table[0])
#
# print("------------Remove second item-------------")
# #5- Supprimer le 2ème élément de la liste
# table = table[:1] + table[2:]
# print(table)