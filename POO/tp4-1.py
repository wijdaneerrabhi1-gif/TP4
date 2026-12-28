# ===========exercice2=====:
# import math
# class form :
#     def aire(self):
#         pass
# class rectangle(form) :
#     def __init__(self,longeur,largeur):
#         self.longeur = longeur
#         self.largeur = largeur
#     def aire(self):
#         return self.largeur*self.longeur
# class cercle(form):
#     def __init__(self,rayon):
#         self.rayon=rayon
#     def aire(self):
#         return math.pi*self.rayon**2
#
# formes=[rectangle(3,2),cercle(5)]
# for forme in formes:
#     print(forme.aire())
#
#
# ===========exercice3=====:
# class paiment :
#     def payer(self,mantant):
#         pass
# class carteBancaire(paiment):
#     def payer(self,mantant):
#         print("le mantant payer par carte bancaire est :",mantant)
# class paypal(paiment):
#     def payer(self,mantant):
#         print("le mantant payer par paypal est",mantant)
# class especes(paiment):
#     def payer(self,mantant):
#         print("le mantant payer par espece est :",mantant)
#
# paiments=[carteBancaire(),paypal(),especes()]
# for paiment in paiments:
#     print(paiment.payer(100))
#
# ===========exercice4=====:
# class transport:
#     def __init__(self,nom,vitesse):
#         self.nom = nom
#         self.vitesse = vitesse
#     def deplace(self):
#         print(self.nom,"est deplacer ")
#     def temps_parcours(self,distance):
#         return distance/self.vitesse
#
# class voiture(transport):
#     def __init__(self, nom, vitesse, carburant):
#         super().__init__(nom, vitesse)
#         self.carburant = carburant
#     def deplace(self):
#         print(f"la voiture {self.nom} roule à {self.vitesse} avec du {self.carburant}")
#
# class velo(transport):
#     def __init__(self, nom, vitesse, type_velo):
#         super().__init__(nom, vitesse)
#         self.type_velo = type_velo
#     def deplace(self):
#         print(f"le vélo {self.nom} avance à {self.vitesse} avec du type {self.type_velo}")
#
# class avion(transport):
#     def __init__(self, nom, vitesse, altitude):
#         super().__init__(nom, vitesse)
#         self.altitude = altitude
#     def deplace(self):
#         print(f"l'avion {self.nom} vole à {self.vitesse} km/h à {self.altitude}")
#
# transports=[voiture("dacia",100,"diesel"),
#             velo("cc",20,"scoutter"),
#             avion("AAAA",500,1000)
#             ]
# for transport in transports:
#     print(transport.deplace())
#     print(transport.temps_parcours(200))


