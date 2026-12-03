import numpy as np
import time
stime = time.time()

class Propagation:
    def __init__(self, x, y, p):
        self.matrice = np.zeros((x, y))
        self.matricejs = np.copy(self.matrice)
        self.matricedied = np.copy(self.matrice)
        self.matrice[int(np.floor(x//2)), int(np.floor(x//2))] = 1
        self.x = x
        self.y = y
        
    def propagation(self, repetitions):
        for i in range(repetitions):
            for x in range(self.x):
                for y in range(self.y):
                    pmort = self.matricedied[x, y]
                    pcase = self.matrice[x, y]
                    pvoisins = [
                        self.matrice[x + 1, y] if x != self.x - 1 else 0,
                        self.matrice[x, y + 1] if y != self.y - 1 else 0,
                        self.matrice[x - 1, y] if x != 0 else 0,
                        self.matrice[x, y - 1] if x != 0 else 0
                        ]
                    
virus = Propagation(5, 5, 0.5)
état = virus.propagation(5)
print(état)

etime = time.time()
texec = etime - stime
print(texec)