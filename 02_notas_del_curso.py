# Promedio ponderado de un curso
# Un curso tiene prácticas (40 %), examen parcial (25 %) y examen final (35 %).
# Se ingresan varias prácticas, se elimina la nota más baja y se calcula
# el promedio final y la condición del alumno (se aprueba con 11).

n = int(input("¿Cuántas prácticas rindió?: "))
practicas = []
for i in range(n):
    nota = float(input(f"Nota de la práctica {i + 1}: "))
    while nota < 0 or nota > 20:
        nota = float(input("Nota inválida, ingrese de 0 a 20: "))
    practicas.append(nota)

if n > 1:
    practicas.remove(min(practicas))   # se elimina la nota más baja

prom_practicas = sum(practicas) / len(practicas)
parcial = float(input("Nota del examen parcial: "))
final = float(input("Nota del examen final: "))

promedio = prom_practicas * 0.40 + parcial * 0.25 + final * 0.35
print(f"Promedio de prácticas: {prom_practicas:.2f}")
print(f"Promedio final: {promedio:.2f}")

if promedio >= 11:
    print("Condición: APROBADO")
else:
    falta = (11 - (prom_practicas * 0.40 + parcial * 0.25)) / 0.35
    print("Condición: DESAPROBADO")
    print(f"Con el resto de notas iguales, necesitaba {falta:.2f} en el final.")
