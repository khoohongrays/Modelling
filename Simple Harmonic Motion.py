import math
import matplotlib.pyplot as plt
Type = input("Spring or Pendulum: ").lower()

#Spring:
if Type == "spring":
    m = float(input("Mass of the object (kg): "))
    k = float(input("Spring constant of the spring (N/m): "))
    A = float(input("Amplitude (meters): "))
    w = math.sqrt(k/m)
    T = (2 * math.pi) / w
    f = 1 / T
    v_0 = w * A
    a_0 = -w**2 * A
    t_1 = 0
    t = t_1
    dt = T / 100
    t_list = [t_1]
    s_list = [A]
    v_list = [0]
    a_list = [a_0]
    while t <  4*T:
        t += dt
        s = A * math.cos(w*t)
        v = -A * w * math.sin(w*t)
        a = -w**2 * s
        s_list.append(s)
        v_list.append(v)
        a_list.append(a)
        t_list.append(t)
    plt.plot(t_list, s_list)
    plt.title("Displacement over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Displacement (m)")
    plt.grid(True)
    plt.show()

    plt.plot(t_list, v_list)
    plt.title("Velocity over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Velocity (m/s)")
    plt.grid(True)
    plt.show()

    plt.plot(t_list, a_list)
    plt.title("Acceleration over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Acceleration (m/s^2)")
    plt.grid(True)
    plt.show()

    print(f"Angular frequency = {w:.2f} rad/s")
    print(f"Period = {T:.2f} s")
    print(f"Frequency = {f:.2f} Hz")
    print(f"Maximum Velocity = {v_0:.2f} m/s")
    print(f"Maximum Acceleration = {a_0:.2f} m/s^2")
    print("Find velocity at any displacement!")
    x = input("Enter displacement value (meters) or enter 'quit' if not needed: ")
    if x == "quit":
        print("Thanks for using!")
    else:
        x = float(x)
        v = w * math.sqrt(A**2 - x**2)
        print(f"Velocity = {v:.2f} m/s")

#Pendulum:
elif Type == "pendulum":
    L = float(input("Length of the Pendulum (meters): "))
    D = float(input("Angular displacement (degrees): "))
    theta = D * math.pi / 180
    A = L * theta
    g = 9.81
    w = math.sqrt(g/L)
    T = (2 * math.pi) / w
    f = 1 / T
    v_0 = w * A
    a_0 = -w ** 2 * A
    t_1 = 0
    t = t_1
    dt = T / 100
    t_list = [t_1]
    s_list = [A]
    v_list = [0]
    a_list = [a_0]
    while t <  4*T:
        t += dt
        s = A * math.cos(w*t)
        v = -A * w * math.sin(w*t)
        a = -w**2 * s
        s_list.append(s)
        v_list.append(v)
        a_list.append(a)
        t_list.append(t)
    plt.plot(t_list, s_list)
    plt.title("Displacement over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Displacement (m)")
    plt.grid(True)
    plt.show()

    plt.plot(t_list, v_list)
    plt.title("Velocity over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Velocity (m/s)")
    plt.grid(True)
    plt.show()

    plt.plot(t_list, a_list)
    plt.title("Acceleration over Time")
    plt.xlabel("Time (s)")
    plt.ylabel("Acceleration (m/s^2)")
    plt.grid(True)
    plt.show()

    print(f"Amplitude = {A:.2f} m")
    print(f"Angular frequency = {w:.2f} rad/s")
    print(f"Period = {T:.2f} s")
    print(f"Frequency = {f:.2f} Hz")
    print(f"Maximum Velocity = {v_0:.2f} m/s")
    print(f"Maximum Acceleration = {a_0:.2f} m/s^2")
    print("Find velocity at any displacement!")
    F = input("Enter Angle value (degrees) or enter 'quit' if not needed: ")
    if F == "quit":
        print("Thanks for using!")
    else:
        F = float(F)
        b = F * math.pi / 180
        x = L * b
        v = w * math.sqrt(A ** 2 - x ** 2)
        print(f"Velocity = {v:.2f} m/s")