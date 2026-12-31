import math
import matplotlib.pyplot as plt
print("Welcome to projectile motion simulator for sphere")
u = float(input("Initial velocity (m/s) = "))
theta = float(input("angle (degrees) = "))
A = theta*(math.pi/180)
rho = float(input("Air density (kgm^-3) = "))
C_d = 0.47
r = float(input("Radius (m) = "))
m = float(input("mass (kg) = "))
g = float(input("gravity (m/s2) = "))
t = 0
H = 0
T = 0
R = 0
u_x = u * math.cos(A)
u_y = u * math.sin(A)
v_x = u_x
v_y = u_y
y = 0
x = 0
y_list = [0]
x_list = [0]
a_x = 0
a_y = g
k = 0.5 * rho * C_d * math.pi*r**2
while y >= 0:
    v_x_old = v_x
    v_y_old = v_y
    v = math.sqrt((v_x) ** 2 + (v_y) ** 2)
    a_x = -(k / m) * v * (v_x)
    a_y = -(k / m) * v * (v_y) - g
    v_x = v_x + (a_x) * 0.01
    v_y = v_y + (a_y) * 0.01
    print(f"when t = {t:.2f}s, x = {x:.2f}m, y = {y:.2f}m")
    y += (v_y + v_y_old)*0.01 / 2
    if y < 0:
        break
    y_list.append(y)
    if y > H:
        H = y
    x += (v_x + v_x_old)*0.01 / 2
    x_list.append(x)
    if x > R:
        R = x
    t += 0.01
print(f"Total Flight Time = {t:.2f}s")
print(f"Maximum Height = {H:.2f}m")
print(f"Range = {R:.2f}m")
plt.plot(x_list, y_list)
plt.title("Projectile Motion with air resistance")
plt.xlabel("Displacement x (m)")
plt.ylabel("Height y (m)")
plt.grid(True)
plt.show()
