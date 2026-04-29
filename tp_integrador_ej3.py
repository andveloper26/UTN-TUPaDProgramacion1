# -------------------------------------------- #
# Ejercicio 3 — “Agenda de Turnos con Nombres” #
# -------------------------------------------- #

# Operador
operador = input("Ingrese su nombre: ").strip()
while not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ").strip()

# Turnos (vacíos = "")
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

while True:
    print("\n--- MENÚ ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ").strip()

    if not opcion.isdigit():
        print("Error. Ingrese un número.")
        continue

    opcion = int(opcion)

    # ---------------- RESERVAR ----------------
    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ").strip()
        while dia not in ["1", "2"]:
            dia = input("Error. Día (1=Lunes, 2=Martes): ").strip()

        nombre = input("Nombre del paciente: ").strip()
        while not nombre.isalpha():
            nombre = input("Error. Solo letras: ").strip()

        # LUNES
        if dia == "1":
            if nombre in [lunes1, lunes2, lunes3, lunes4]:
                print("Ese paciente ya tiene turno el lunes.")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay cupos disponibles el lunes.")

        # MARTES
        else:
            if nombre in [martes1, martes2, martes3]:
                print("Ese paciente ya tiene turno el martes.")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay cupos disponibles el martes.")

    # ---------------- CANCELAR ----------------
    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ").strip()
        while dia not in ["1", "2"]:
            dia = input("Error. Día (1=Lunes, 2=Martes): ").strip()

        nombre = input("Nombre a cancelar: ").strip()
        while not nombre.isalpha():
            nombre = input("Error. Solo letras: ").strip()

        encontrado = False

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                encontrado = True
            elif lunes2 == nombre:
                lunes2 = ""
                encontrado = True
            elif lunes3 == nombre:
                lunes3 = ""
                encontrado = True
            elif lunes4 == nombre:
                lunes4 = ""
                encontrado = True
        else:
            if martes1 == nombre:
                martes1 = ""
                encontrado = True
            elif martes2 == nombre:
                martes2 = ""
                encontrado = True
            elif martes3 == nombre:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado.")
        else:
            print("No se encontró el turno.")

    # ---------------- VER AGENDA ----------------
    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ").strip()
        while dia not in ["1", "2"]:
            dia = input("Error. Día (1=Lunes, 2=Martes): ").strip()

        if dia == "1":
            print("\nLunes:")
            print("1:", lunes1 if lunes1 != "" else "(libre)")
            print("2:", lunes2 if lunes2 != "" else "(libre)")
            print("3:", lunes3 if lunes3 != "" else "(libre)")
            print("4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("\nMartes:")
            print("1:", martes1 if martes1 != "" else "(libre)")
            print("2:", martes2 if martes2 != "" else "(libre)")
            print("3:", martes3 if martes3 != "" else "(libre)")

    # ---------------- RESUMEN ----------------
    elif opcion == 4:
        ocupados_lunes = sum([lunes1 != "", lunes2 != "", lunes3 != "", lunes4 != ""])
        ocupados_martes = sum([martes1 != "", martes2 != "", martes3 != ""])

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("\nResumen:")
        print(f"Lunes: {ocupados_lunes} ocupados / {libres_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados / {libres_martes} libres")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos.")

    # ---------------- SALIR ----------------
    elif opcion == 5:
        print("Sistema cerrado.")
        break

    else:
        print("Opción inválida.")