# -------------------------------------- #
# Ejercicio 5 — “La Arena del Gladiador” #
# -------------------------------------- #

print("--- BIENVENIDO A LA ARENA ---")

# nombre
nombre = input("Nombre del Gladiador: ").strip()
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ").strip()

# stats
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_base = 15
danio_enemigo = 12
turno_jugador = True

print("\n=== INICIO DEL COMBATE ===")

# loop principal
while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ").strip()

    # validación
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: Ingrese un número válido.")
        opcion = input("Opción: ").strip()

    opcion = int(opcion)

    # ---------------- ATAQUE PESADO ----------------
    if opcion == 1:
        danio = danio_base

        if vida_enemigo < 20:
            danio = danio_base * 1.5
            print("¡Golpe crítico!")

        vida_enemigo -= danio
        print(f"Le pegaste al enemigo por {danio} de daño.")

    # ---------------- RAFAGA ----------------
    elif opcion == 2:
        print(">> ¡Metés una ráfaga de golpes!")

        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    # ---------------- CURAR ----------------
    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 de vida.")
        else:
            print("No te quedan pociones... te comés el turno.")

    # ---------------- ATAQUE ENEMIGO ----------------
    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print(f">> El enemigo te pegó por {danio_enemigo} de daño.")

# ---------------- RESULTADO ----------------
if vida_jugador > 0:
    print(f"\nVICTORIA. {nombre} ganó la pelea.")
else:
    print("\nDERROTA. Te hicieron pelota.")