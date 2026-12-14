#============exercice1:
# -------1--------:
chambres = [ "Chambre1" ,"Chambre2","Chambre3","Chambre4"]

def afficher_chambres():
    print(chambres)

def ajouter_chambre(chambre5):
    chambres.append(chambre5)

def ajouter_par_indice(indice, chambre):
    chambres.insert(indice, chambre)

def supprimer_dernier():
    chambres.pop()

def supprimer_par_indice(indice):
    chambres.pop(indice)

def modifier_chambre(indice, nouveau_nom):
    chambres[indice] = nouveau_nom

def chercher_chambres(nom,indice):
    if nom in chambres:
        return chambres.index(nom)

def calcule_chambres():
    return len(chambres)

# -------2--------:
chalets = ["Chalet1","Chalet2","Chalet3"]
chambres.extend(chalets)
print(chambres)

# -------3--------:
dictionnaire = {}

for i in range(len(chambres)):
    dictionnaire[i + 1] = chambres[i]

print(dictionnaire)