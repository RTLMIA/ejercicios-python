# Adivina el número
# La computadora piensa un número del 1 al 100 y el jugador tiene
# 7 intentos. Después de cada intento recibe una pista.

import random

secreto = random.randint(1, 100)
intentos = 7

print("Pensé un número del 1 al 100. Tienes 7 intentos.")
while intentos > 0:
    numero = int(input("Tu número: "))
    intentos -= 1
    if numero == secreto:
        print(f"¡Correcto! Lo lograste con {7 - intentos} intentos.")
        break
    elif numero < secreto:
        print(f"Es mayor. Te quedan {intentos} intentos.")
    else:
        print(f"Es menor. Te quedan {intentos} intentos.")
else:
    print(f"Se acabaron los intentos. El número era {secreto}.")
