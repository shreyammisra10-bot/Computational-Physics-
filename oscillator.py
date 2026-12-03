import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

#Simple harmonic osccilator 
m = 1.0

k = 4.0
omega = np.sqrt(k/m)

def oscillator (t, y):

 x,v = y 
 return [v, -(k/m)*x]

t = np.linspace(0, 10, 500)

solution = solve_ivp( oscillator,
                     [0, 10],
                     [1, 0],
                     t_eval=t)

plt.plot(t, solution.y[0])
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Simple Harmonic Oscillator")
plt.grid()
plt.show()

print("Angular frequency:", omega)