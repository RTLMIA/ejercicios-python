# Graficar funciones (como en Matemáticas I)
# Grafica una función cuadrática y su recta tangente en un punto elegido.
# Requiere: pip install matplotlib numpy  (también funciona en Google Colab)

import numpy as np
import matplotlib.pyplot as plt

a = float(input("Coeficiente a de f(x) = ax² + bx + c: "))
b = float(input("Coeficiente b: "))
c = float(input("Coeficiente c: "))
x0 = float(input("Punto x0 para la recta tangente: "))

def f(x):
    return a * x**2 + b * x + c

pendiente = 2 * a * x0 + b          # derivada f'(x) = 2ax + b
y0 = f(x0)

x = np.linspace(x0 - 5, x0 + 5, 200)
plt.plot(x, f(x), label="f(x)")
plt.plot(x, pendiente * (x - x0) + y0, "--", label=f"tangente en x = {x0}")
plt.scatter([x0], [y0], color="black")
plt.axhline(0, color="gray", linewidth=0.5)
plt.axvline(0, color="gray", linewidth=0.5)
plt.title(f"f(x) = {a}x² + {b}x + {c}")
plt.legend()
plt.grid(alpha=0.3)
plt.show()

print(f"f({x0}) = {y0:.2f}   pendiente de la tangente = {pendiente:.2f}")
