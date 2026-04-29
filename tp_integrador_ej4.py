# -------------------------------------- #
# Ejercicio 4 — “Escape ROOM: La bóveda” #
# -------------------------------------- #

# variables del inicio
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

# nombre del agente
nombre = input("Nombre del agente: ").strip()
while not nombre.isalpha():
    nombre = input("Error, solo letras: ").strip()

# loop del juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    # chequeo bloqueo por alarma
    if alarma and tiempo <= 3:
        print("Se activó todo y se bloqueó la bóveda. Fuiste.")
        break

    print("\n--- ESTADO ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {'ON' if alarma else 'OFF'}")

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Qué hacés: ").strip()
    while not opcion.isdigit():
        opcion = input("Mandá un número: ").strip()

    opcion = int(opcion)

    # ---------------- FORZAR ----------------
    if opcion == 1:
        racha_forzar += 1

        energia -= 20
        tiempo -= 2

        # anti spam
        if racha_forzar == 3:
            alarma = True
            print("La forzaste demasiado y se trabó todo. Alarma activada.")
            continue

        # riesgo si estás jugado de energía
        if energia < 40:
            riesgo = input("Tirate un número del 1 al 3: ").strip()
            while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                riesgo = input("Dale bien, 1, 2 o 3: ").strip()

            if int(riesgo) == 3:
                alarma = True
                print("Saltó la alarma.")

        if not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura.")

    # ---------------- HACKEAR ----------------
    elif opcion == 2:
        racha_forzar = 0

        energia -= 10
        tiempo -= 3

        for i in range(4):
            print(f"Hackeando... paso {i+1}/4")
            codigo_parcial += "A"

        print("Código parcial:", codigo_parcial)

    # ---------------- DESCANSAR ----------------
    elif opcion == 3:
        racha_forzar = 0

        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1

        if alarma:
            energia -= 10
            print("La alarma te está drenando energía.")

        print("Te tomaste un respiro.")

    else:
        print("Esa opción no existe.")

# resultado final
if cerraduras_abiertas == 3:
    print(f"\nBien ahí {nombre}, abriste todo. Ganaste.")
elif energia <= 0 or tiempo <= 0:
    print("\nTe quedaste sin energía o sin tiempo. Perdiste.")