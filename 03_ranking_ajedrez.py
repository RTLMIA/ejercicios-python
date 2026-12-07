# Mini torneo de ajedrez
# Se registran los jugadores de un torneo con sus puntos
# (victoria = 1, empate = 0.5, derrota = 0) y se muestra la tabla ordenada.

jugadores = []
n = int(input("¿Cuántos jugadores hay?: "))

for i in range(n):
    nombre = input(f"Nombre del jugador {i + 1}: ")
    victorias = int(input("  Victorias: "))
    empates = int(input("  Empates: "))
    derrotas = int(input("  Derrotas: "))
    puntos = victorias * 1 + empates * 0.5
    jugadores.append([nombre, puntos, victorias + empates + derrotas])

# ordenar de mayor a menor puntaje
jugadores.sort(key=lambda j: j[1], reverse=True)

print("\nTABLA DEL TORNEO")
print("Pos  Jugador         Puntos  Partidas")
for pos, j in enumerate(jugadores, start=1):
    print(f"{pos:<4} {j[0]:<15} {j[1]:<7} {j[2]}")

print(f"\nCampeón: {jugadores[0][0]} con {jugadores[0][1]} puntos")
