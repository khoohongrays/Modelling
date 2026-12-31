import math
def f(x):
    return x**5 - x**3 + 2*x**2 - x
def df(x):
    return 5*x**4 - 3*x**2 + 4*x -1
x_0 = float(input("Initial guess x: "))
x_list = [x_0]
t = 1
while True:
    try:
        x_new = x_0 - (f(x_0) / df(x_0))
    except ZeroDivisionError:
        print("Derivative is zero! Cannot divide by zero!")
        break
    if abs(x_new - x_0) > 1e-8:
        x_list.append(x_new)
        x_0 = x_new
        t += 1
    else:
        x_list.append(x_new)
        t += 1
        print(x_list)
        print(f"x = {x_new:.8f}")
        print(f"Number of Guesses: {t}")
        break