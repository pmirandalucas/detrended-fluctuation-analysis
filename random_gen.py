import numpy as np
import matplotlib.pyplot as plt
import sys

def gen(alpha, i, N, phi):
    return sum([np.cos(2*np.pi*k*i/N + phi[k])*np.sqrt(k**(-alpha)*(2*np.pi/N)**(1-alpha))
                   for k in range(1,int(N/2))])


if __name__ == '__main__':
    np.random.seed(333)
    N = 4096
    for a in np.linspace(0, 3, 31):
        alpha = float(a)
        print(alpha)
        phi = np.random.random(int(N/2))*2*np.pi
        ep = [ gen(alpha, i, N, phi)  for i in range(1, N)]

        f_name = f"./data/random_generated_alpha_{str(alpha).replace(".","")}.dat"
        np.savetxt(f_name, ep/np.max(np.abs(ep)))
        
