# Validar una contraseña al crear una cuenta
# Revisa que la contraseña cumpla las reglas y dice cuáles faltan.

clave = input("Crea una contraseña: ")
errores = []

if len(clave) < 8:
    errores.append("tener al menos 8 caracteres")
if not any(ch.isupper() for ch in clave):
    errores.append("tener una letra mayúscula")
if not any(ch.islower() for ch in clave):
    errores.append("tener una letra minúscula")
if not any(ch.isdigit() for ch in clave):
    errores.append("tener un número")
if " " in clave:
    errores.append("no tener espacios")

if errores:
    print("La contraseña no es válida. Le falta:")
    for e in errores:
        print("  -", e)
else:
    print("Contraseña válida.")
