# Pasaje de bus en temporada
# Una empresa de buses cobra un precio base por asiento. En feriados el
# pasaje sube 30 %, y si el pasajero es estudiante recibe 15 % de descuento
# sobre el precio final. El programa calcula cuánto paga un grupo.

precio_base = float(input("Precio base del pasaje (S/): "))
cantidad = int(input("¿Cuántos pasajes compra?: "))
feriado = input("¿Es feriado? (s/n): ").strip().lower()
estudiantes = int(input("¿Cuántos de ellos son estudiantes?: "))

if estudiantes > cantidad:
    print("Error: no puede haber más estudiantes que pasajes.")
else:
    precio = precio_base
    if feriado == "s":
        precio = precio * 1.30

    normales = cantidad - estudiantes
    total = normales * precio + estudiantes * precio * 0.85

    print(f"Precio por asiento: S/ {precio:.2f}")
    print(f"Total a pagar por {cantidad} pasajes: S/ {total:.2f}")
