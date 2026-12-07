# Transportar un acorde de guitarra
# Al usar capotraste, la forma que se toca suena más aguda.
# El programa indica qué acorde suena realmente según el traste del capo.

notas = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]

acorde = input("Acorde que tocas (ej. Sol, La, Mi): ").strip().capitalize()
capo = int(input("¿En qué traste pones el capotraste? (0-11): "))

if acorde not in notas:
    print("Acorde no reconocido. Usa: " + ", ".join(notas))
elif capo < 0 or capo > 11:
    print("El capotraste debe ir entre el traste 0 y 11.")
else:
    posicion = notas.index(acorde)
    nueva = (posicion + capo) % 12      # se vuelve a Do después de Si
    print(f"Tocas la forma de {acorde} con capo en {capo}: suena {notas[nueva]}.")
