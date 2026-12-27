

import math
from collections import Counter

def distance(point1, point2):
    somme = 0

    for i in range(len(point1)):
        somme += (point1[i] - point2[i]) ** 2

    return math.sqrt(somme)


def knn(donnees, nouveau_point, k):
    if k < 1 or k > len(donnees):
        raise ValueError("k doit être compris entre 1 et le nombre de points.")

    distances = []

    for point, classe in donnees:
        d = distance(point, nouveau_point)
        distances.append((d, classe))

    distances.sort(key=lambda element: element[0])
    voisins = distances[:k]
    classes_voisins = [voisin[1] for voisin in voisins]

    return Counter(classes_voisins).most_common(1)[0][0]


# Données déjà classées
donnees = [
    ([1, 2], "A"),
    ([2, 3], "A"),
    ([3, 1], "A"),
    ([6, 5], "B"),
    ([7, 7], "B"),
    ([8, 6], "B")
]

print("Classification avec k-NN")
print("Entre q comme première coordonnée pour quitter.")

k = 3

while True:
    saisie_x = input("\nCoordonnée x (ou q pour quitter) : ")

    if saisie_x.lower() == "q":
        print("Fin du programme.")
        break

    try:
        x = float(saisie_x.replace(",", "."))
        y = float(input("Coordonnée y : ").replace(",", "."))

        nouveau_point = [x, y]
        classe = knn(donnees, nouveau_point, k)

        print("Classe prédite :", classe)

        # On garde le point et sa classe pour les prédictions suivantes
        donnees.append((nouveau_point, classe))

    except ValueError as erreur:
        print("Entrée invalide :", erreur)