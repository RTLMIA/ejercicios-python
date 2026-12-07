# Control de gastos de la semana
# Se registran los gastos diarios por categoría hasta escribir "fin".
# Al final se muestra el total, el gasto por categoría y el día más caro.

gastos_categoria = {}
gasto_por_dia = {}

print("Registra tus gastos. Escribe 'fin' en el día para terminar.")
while True:
    dia = input("Día (lunes, martes...): ").strip().lower()
    if dia == "fin":
        break
    categoria = input("Categoría (comida, pasajes, útiles, otros): ").strip().lower()
    monto = float(input("Monto (S/): "))
    if monto <= 0:
        print("El monto debe ser mayor a 0, no se registró.")
        continue
    gastos_categoria[categoria] = gastos_categoria.get(categoria, 0) + monto
    gasto_por_dia[dia] = gasto_por_dia.get(dia, 0) + monto

if gasto_por_dia:
    total = sum(gasto_por_dia.values())
    print(f"\nTotal de la semana: S/ {total:.2f}")
    for cat, monto in gastos_categoria.items():
        print(f"  {cat:<10} S/ {monto:>8.2f}  ({monto / total * 100:.1f} %)")
    dia_mayor = max(gasto_por_dia, key=gasto_por_dia.get)
    print(f"Día con más gasto: {dia_mayor} (S/ {gasto_por_dia[dia_mayor]:.2f})")
else:
    print("No se registraron gastos.")
