import math
import random
import matplotlib.pyplot as plt

N = int(input("Number of collisions: "))
L = 1
x = 0
x_list = [0]
y = 0
y_list = [0]
w = 0.5 * float(input("Length of square container: "))
for i in range(N):
    theta = random.uniform(0, 2 * math.pi)
    x += L * math.cos(theta)
    y += L * math.sin(theta)
    wall_hit_horizontal = 0
    wall_hit_vertical = 0
    while abs(x) > w or abs(y) > w:
        if (abs(x) > w and abs(y) < w) or wall_hit_vertical == 1:
            if x > w:
                x = w
                y = y_list[-1] + (w - x_list[-1]) * math.tan(theta)
            else:
                x = -w
                y = y_list[-1] + (-w - x_list[-1]) * math.tan(theta)
            x_list.append(x)
            y_list.append(y)
            L_in = abs((x - x_list[-2]) / math.cos(theta))
            L_rem = L - L_in
            if y - y_list[-2] != 0:
                x += L_rem * math.cos(math.pi - theta)
                y += L_rem * math.sin(math.pi - theta)
            else:
                x += L_rem * math.cos(math.pi - theta)
                y = y_list[-2]
            wall_hit_vertical = 0
            theta = math.pi - theta
        elif (abs(x) < w and abs(y) > w) or wall_hit_horizontal == 1:
            if y > w:
                y = w
                x = x_list[-1] + ((w - y_list[-1]) * (1 / math.tan(theta)))
            else:
                y = -w
                x = x_list[-1] + ((-w - y_list[-1]) * (1 / math.tan(theta)))
            x_list.append(x)
            y_list.append(y)
            L_in = abs((y - y_list[-2]) / math.sin(theta))
            L_rem = L - L_in
            if x - x_list[-2] != 0:
                x += L_rem * math.cos(2*math.pi - theta)
                y += L_rem * math.sin(2*math.pi - theta)
            else:
                x = x_list[-2]
                y += L_rem * math.sin(2 * math.pi - theta)
            wall_hit_horizontal = 0
            theta = 2 * math.pi - theta
        else:
            m = (y - y_list[-1]) / (x - x_list[-1])
            c = y_list[-1] - m * x_list[-1]
            if x > 0 and y > 0:
                if m * w + c > w:
                    wall_hit_horizontal = 1
                elif m * w + c < w:
                    wall_hit_vertical = 1
            elif x > 0 and y < 0:
                if m * w + c > -w:
                    wall_hit_vertical = 1
                elif m * w + c < -w:
                    wall_hit_horizontal = 1
            elif x < 0 and y > 0:
                if m * -w + c > w:
                    wall_hit_horizontal = 1
                elif m * -w + c < w:
                    wall_hit_vertical = 1
            else:
                if m * -w + c > -w:
                    wall_hit_vertical = 1
                elif m * -w + c < -w:
                    wall_hit_horizontal = 1
    x_list.append(x)
    y_list.append(y)
x_T = x_list[-1]
y_T = y_list[-1]
L_T = math.sqrt(x_T**2 + y_T**2)
print(f"Final displacement of particle = {L_T:.2f}")

plt.plot([-w, w, w,-w, -w], [-w, -w, w, w, -w], color="black", linewidth=2, label="container")
plt.plot(x_list, y_list, label="Path")
plt.scatter([0], [0], color="green", label="start", zorder=10)
plt.scatter([x_T], [y_T], color="red", label="end", zorder=10)
plt.axis("equal")
plt.legend()
plt.grid(True)
plt.show()