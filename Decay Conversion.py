import math
import matplotlib.pyplot as plt
A_0 = int(input("Initial amount of nuclei A: "))
B_0 = int(input("Initial amount of nuclei B: "))
C_0 = int(input("Initial amount of nuclei C: "))
h_A = int(input("Half life of nucleus A (seconds): "))
h_B = int(input("Half life of nucleus B (seconds): "))
t = 0
dt = 0.01
t_list = [0]
lam_A = math.log(2) / h_A
lam_B = math.log(2) / h_B
A = A_0
A_list = [A_0]
B = B_0
B_list = [B]
C = C_0
C_list = [C_0]
while A + B > 2:
    A += -lam_A*A*dt
    A_list.append(A)
    B += lam_A*A*dt - lam_B*B*dt
    B_list.append(B)
    C += lam_B*B*dt
    C_list.append(C)
    t += dt
    t_list.append(t)
plt.plot(t_list, C_list, label="C (Stable)")
plt.plot(t_list, B_list, label="B (Intermediate)")
plt.plot(t_list, A_list, label="A (Parent)")
plt.title("Substance Conversion")
plt.xlabel("Time (seconds)")
plt.ylabel("Number of nuclei")
plt.grid(True)
plt.legend()
plt.show()