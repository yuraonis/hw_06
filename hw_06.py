import math
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
import numpy as np

# диференціальне рівняння
def f(x, y):
    return 2 * x - y

# аналітичний розв’язок
def exact_solution(x):
    return 2 * x - 2 + 3 * math.exp(-x)

# метод Ейлера
def euler_method(x0, y0, h, n):
    x = x0
    y = y0
    xs = [x]
    ys = [y]

    for _ in range(n):
        y = y + h * f(x, y)
        x = x + h
        xs.append(x)
        ys.append(y)

    return xs, ys

# метод Рунге-Кутта 4-го порядку
def runge_kutta(x0, y0, h, n):
    x = x0
    y = y0
    xs = [x]
    ys = [y]

    for _ in range(n):
        k1 = f(x, y)
        k2 = f(x + h/2, y + h*k1/2)
        k3 = f(x + h/2, y + h*k2/2)
        k4 = f(x + h, y + h*k3)

        y = y + h * (k1 + 2*k2 + 2*k3 + k4) / 6
        x = x + h

        xs.append(x)
        ys.append(y)

    return xs, ys

# побудова графіків
def plot_results():
    x0 = 0
    y0 = 1
    b = 5

    plt.figure(figsize=(9, 6))

    x_exact = np.linspace(x0, b, 400)
    y_exact = [exact_solution(x) for x in x_exact]
    plt.plot(x_exact, y_exact, label="Аналітичний розв’язок", linewidth=2)

    for h in [0.1, 0.2]:
        n = int((b - x0) / h)

        xe, ye = euler_method(x0, y0, h, n)
        plt.plot(xe, ye, '--', label=f"Ейлер, h={h}")

        xr, yr = runge_kutta(x0, y0, h, n)
        plt.plot(xr, yr, '-.', label=f"Рунге-Кутта 4, h={h}")

    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Розв’язання y' = 2x - y")
    plt.legend()
    plt.grid(True)
    plt.show()

# інтерфейс
root = tk.Tk()
root.title("Чисельні методи для ДР")

frame = ttk.Frame(root, padding=20)
frame.pack()

label = ttk.Label(
    frame,
    text="Розв’язання диференціального рівняння y' = 2x - y\n"
         "Метод Ейлера та Рунге-Кутта 4-го порядку",
    justify="center"
)
label.pack(pady=10)

button = ttk.Button(frame, text="Побудувати графіки", command=plot_results)
button.pack(pady=10)

root.mainloop()
