# Reponses TP 1 


## 1.1.1. La théorie



### Exercice 1 

Memory:
  System RAM: total: 16 GiB available: 15.4 GiB used: 3.69 GiB (24.0%)
  Array-1: capacity: 64 GiB slots: 4 modules: 2 EC: None
  Device-1: Channel-B DIMM1 type: DDR4 size: 8 GiB speed: spec: 3200 MT/s
    actual: 2667 MT/s
  Device-2: Channel-B DIMM2 type: no module installed
  Device-3: Channel-A DIMM3 type: DDR4 size: 8 GiB speed: spec: 3200 MT/s
    actual: 2667 MT/s
  Device-4: Channel-A DIMM4 type: no module installed


1. Combien de barrettes mémoire sont installées ? 
    4 barettes de 8 
2. Quel est leur type ?
    DDR4 
3. Quelle est leur vitesse ?
    3200MT/s 
    actuel : 2667MT/s
4. Calculez la bande passante à partir de ces caractéristiques.
    2 * 8 * 2667 = 42GB/s

 ### Exercice 2

 Donnez les bandes passantes théoriques pour les processeurs suivants :
1. Intel Xeon 7 de génération Diamond Rapids, avec 16 canaux de MCR DIMM
à une vitesse de 12800 MT/s, avec des transactions de 64 bits.
    16 * 8 * 12000 = 1.6TB/s
2. Nvidia Vera, avec 8 modules de mémoire LPDDR5X à 9600 MT/s, chaque
module disposant lui même de 2 canaux, avec des transactions de 64 bits
par canal.
    8 * 2 * 8 * 9600 = 12TB/s
3. AMD Ryzen 9, avec 2 modules de DDR5 6400 MT/s, transactions de 64
bits.
    2 * 8 * 8400 = 100GB/s

## 1.1.2. La pratique 

### Exercice 3
Quel est le pourcentage de la bande passante théorique obtenu ? 
    29213.33


## 1.2. Puissance de calcul

1. À l’aide de la commande lscpu, identifier le processeur de votre machine,
sa fréquence et le nombre de coeurs
    Intel(R) Core(TM) i5-10600 CPU @ 3.30GHz avec 6 coeurs 
2. En multipliant 32 FLOP par la fréquence et le nombre de coeurs, vous
obtenez la puissance théorique de votre processeur. Cette mesure est
assez optimiste car elle ne tient pas compte du fait que la fréquence n’est
pas constante suivant le nombre de coeurs utilisés et leur charge. Sur
les machines récentes, les coeurs peuvent être également hétérogènes en
terme de puissance et fréquence

32 * 6 * 3.3 = 633 GFlops

# 2. Réduction

## 2.1. Python

Exercice 5
1. Écrire un code pour tester les performances de ces différentes combinai
sons pour des tableaux de taille 10.000.000 et 100.000.000 éléments.
2. Quelles sont les bandes passantes mesurées pour les différentes combi
naisons ?
3. Quelle est la meilleure combinaison et combien de fois est elle plus
rapide que les autres ?
4. Comment expliquez vous cette différence de performance ?
5. Pensez vous avoir atteint la performance maximale atteignable par votre
machine ?
6. Observez vous des problèmes avec les résultats numériques attendus en
utilisant les tableaux NumPy avec 20 millions d’éléments ? voir Pairwise
summation.