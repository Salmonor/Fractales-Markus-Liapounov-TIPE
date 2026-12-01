import matplotlib.pyplot as plt
import numpy as np
import math
import random


def f(r, x):
    '''(r,float),(x,float)
    Fonction logistique (r doit être un réel de [0,4] et x de [0,1])
    (r,float),(x,float)-> float
    '''
    return r * x * (1 - x)

def feigenbaum(x1, x2, nb, N):
    '''(x1:float,x2:float,nb:int,N:int)
    Script traçant le diagramme de bifurcation de feigenbaum entre les
    points d'abscisses x1 et x2 deux réels de [0,4], nb donne le nombre de
    points N la précision de ces points (N correspond en réalité au rang 
    pour avoir une approximation de la limite des sous suites extraites
    associés au n-cycles de la suite)
    (x1:float,x2:float,nb:int,N:int)->graphique
    '''
    r_range = np.linspace(x1, x2, nb)
    x = []
    y = []
    for r in r_range:
        u = .1
        for _ in range(4*N):#On calcul une quantité suffisante de termes 
                             #pour approcher la limite
            u = f(r, u)
        for _ in range(N):
            u = f(r, u)
            x.append(r)
            y.append(u)

    #Affichage graphique (matplotlib)
    plt.scatter(x, y, marker='.',c='k' ,s=0.00001165)
    plt.xlim(x1, x2)
    plt.ylim(0, 1)
    plt.ylabel('y')
    plt.xlabel('mu')
    plt.savefig("300dpi.png",dpi=500)
    plt.show()

feigenbaum(2,2.6,10000,100) #On trace le graphique