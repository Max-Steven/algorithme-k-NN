ALGORITHME k-NN (K PLUS PROCHES VOISINS)

Ce programme, réalisé entièrement en python, classe un point à partir de sa proximité avec d'autres points dont la classe est déjà connue. IL utilise l'algorithme k-NN

L’utilisateur saisit les coordonnées d’un nouveau point. Le programme calcule sa distance par rapport aux points enregistrés, trouve les trois voisins les plus proches, puis attribue au nouveau point la classe la plus fréquente parmi ces voisins.

Dans cet exemple, les classes disponibles sont 'A' et 'B'.

Le programme commence avec six points déjà classés :

[1, 2]  CLASSE : A
[2, 3]  CLASSE : A
[3, 1]  CLASSE : A
[6, 5]  CLASSE : B
[7, 7]  CLASSE : B
[8, 6]  CLASSE : B

Chaque point est représenté par deux coordonnées. La structure utilisée dans le code associe chaque liste de coordonnées à sa classe, par exemple ([1, 2], "A").




Au démarrage, le programme demande la coordonnée x, puis la coordonnée y.
Le programme affiche ensuite la classe prédite. Pour arrêter le programme, saisir q à la demande de la coordonnée x.
Les coordonnées peuvent être écrites avec un point ou une virgule décimale, par exemple 2.5 ou 2,5.


La fonction "distance" mesure l’écart entre deux points avec la distance euclidienne. Pour deux points à deux coordonnées, elle applique cette formule :
d = sqrt{(x_1-x_2)^2 + (y_1-y_2)^2}

La fonction "knn" calcule la distance entre le point saisi et chaque point des données. Elle trie ensuite les points selon leur distance et garde les trois plus proches.

Le programme compte les classes parmi ces trois voisins. La classe qui apparaît le plus souvent devient la classe prédite pour le nouveau point.

Après la prédiction, le programme ajoute le point et sa classe prédite à la liste des données. Il pourra donc servir de voisin pour les prédictions suivantes.





AUTEUR

LOKONHOUNDE Max-Steven Mahuna