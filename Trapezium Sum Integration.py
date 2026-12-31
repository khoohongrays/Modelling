import math
def f(x):
    return math.exp(-x**2)
a = float(input("Lower bound: "))
b = float(input("Upper bound: "))
n = 10000
h = (b - a) / n
A_T = 0
for i in range(n):
    y_1 = f(a)
    k = a + h
    y_2 = f(k)
    A = 0.5 * (y_1 + y_2) * h
    A_T += A
    a += h
print(A_T)