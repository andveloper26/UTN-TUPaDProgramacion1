# ---------------------------------------------- #
# Ejercicio 2 — “Acceso al Campus y Menú Seguro” #
# ---------------------------------------------- #

# Credenciales fijas
usuario_correcto = "alumno"
clave_correcta = "tup@1234"

intentos = 0
acceso = False

# 1,2,3 → Login con máximo 3 intentos
while intentos < 3:
    usuario = input("Usuario: ").strip()
    clave = input("Clave: ").strip()

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        break
    else:
        intentos += 1
        print("Datos incorrectos")

# 3 → Bloqueo
if not acceso:
    print("CUENTA BLOQUEADA, CONTACTE AL ADMIN")
else:
    # 4 → Menú repetitivo
    while True:
        print("\n--- MENÚ ---")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mensaje motivacional")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        # 5 → Validación
        if not opcion.isdigit():
            print("Error. Ingrese un número del 1 al 4.")
            continue

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Error. Opción fuera de rango.")
            continue

        # Opciones
        if opcion == 1:
            print("Inscripto")

        elif opcion == 2:
            nueva = input("Ingrese nueva clave: ").strip()
            confirmacion = input("Confirme nueva clave: ").strip()

            if nueva == confirmacion:
                clave_correcta = nueva
                print("Clave cambiada correctamente")
            else:
                print("Las claves no coinciden")

        elif opcion == 3:
            print("¡No busques el momento adecuado, haz adecuado el momento!")

        elif opcion == 4:
            print("Saliendo del sistema...")
            break