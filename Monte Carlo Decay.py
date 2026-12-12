import math
import random
import matplotlib.pyplot as plt

N_0 = int(input("Initial number of atoms: "))
t_h = float(input("Half time (Seconds): "))
lam = math.log(2) / t_h
dt = t_h / 1000
t = 0
t_list = [0]
N = N_0
N_list = [N_0]
while N > 0:
    for i in range(N):
        if random.random() < lam * dt:
            N -= 1
    N_list.append(N)
    t += dt
    t_list.append(t)
exact_list = [N_0 * math.exp(-lam*k) for k in t_list]
plt.plot(t_list, N_list, label = "Simulated Decay")
plt.plot(t_list, exact_list, label = "Actual Decay")
plt.title("Monte Carlo Decay")
plt.xlabel("Time/s")
plt.ylabel("Number of atoms")
plt.grid(True)
plt.legend()
plt.show()