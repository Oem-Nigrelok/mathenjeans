import numpy as np
import matplotlib.pyplot as plt

class Grille:
    def __init__(self, x, y, p):
        self.x = x
        self.y = y
        self.p = p
        self.grille = np.zeros((x, y))
        self.grille_js = self.grille.copy()
        self.grille_mort = self.grille.copy()
        self.grille_mortjs = self.grille.copy()
        self.grille[int(np.floor(x / 2)), int(np.floor(y / 2))] = 1
    
    def propagation(self, periode):
        self.grille = np.zeros((self.x, self.y))
        self.grille_js = self.grille.copy()
        self.grille_mort = self.grille.copy()
        self.grille_mortjs = self.grille.copy()
        self.grille[int(np.floor(self.x / 2)), int(np.floor(self.y / 2))] = 1
        for _ in range(periode):
            for x in range(self.x):
                for y in range(self.y):
                    val_case = self.grille[x, y]
                    prob_voisins = [(1 - self.grille_mort[x + 1, y]) * self.grille[x + 1, y] if x != self.x - 1 else 0,
                                    (1 - self.grille_mort[x - 1, y]) * self.grille[x - 1, y] if x != 0 else 0,
                                    (1 - self.grille_mort[x, y + 1]) * self.grille[x, y + 1] if y != self.y - 1 else 0,
                                    (1 - self.grille_mort[x, y - 1]) * self.grille[x, y - 1] if y != 0 else 0]
                    a0 = val_case
                    a1 = prob_voisins[0] * self.p * (1 - (a0)) + a0
                    a2 = prob_voisins[1] * self.p * (1 - (a1)) + a1
                    a3 = prob_voisins[2] * self.p * (1 - (a2)) + a2
                    a4 = prob_voisins[3] * self.p * (1 - (a3)) + a3
                    self.grille_js[x, y] = a4
                    if self.grille[x, y] != 0:
                        self.grille_mortjs[x, y] = a4
                    
            self.grille = self.grille_js.copy()
            self.grille_mort = self.grille_mortjs.copy()
            
            if _ % 10 == 0:
                print(_ / periode * 100)
        if periode != 0:
            print(self.grille_js)
            plt.figure(figsize = (8, 6))
            plt.imshow(self.grille_js, cmap = 'coolwarm', interpolation = 'nearest')
            plt.show()
        else:
            print(self.grille)
            plt.figure(figsize = (8, 6))
            plt.imshow(self.grille, cmap = 'coolwarm', interpolation = 'nearest')
            plt.show()
            
grille = Grille(11, 11, 0.5)
for k in range(5):
    grille.propagation(k)
