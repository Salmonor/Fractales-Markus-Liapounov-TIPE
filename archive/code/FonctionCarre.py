import numpy as np

def f(r, x):
    '''(r,float),(x,float)
    Fonction logistique (r doit être un réel de [0,4] et x de [0,1])
    (r,float),(x,float)-> float
    '''
    return r * x*np.sqrt(1-x)