# ------------------------------- #
# Ejercicio 1 — “Caja del Kiosco” #
# ------------------------------- #


# 1. Nombre del cliente
nombre = input("Ingrese su nombre: ").strip()

while not nombre.isalpha():
    nombre = input("Error. Ingrese un nombre válido (solo letras): ").strip()

# 2. Cantidad de productos
cantidad = input("Ingrese la cantidad de productos: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    cantidad = input("Error. Ingrese un número entero positivo: ")

cantidad = int(cantidad)

# Variables acumuladoras
total_sin_descuento = 0
total_con_descuento = 0

# 3. Carga de productos
for i in range(1, cantidad + 1):
    # Precio
    precio = input(f"Producto {i} - Precio: ")
    while not precio.isdigit():
        precio = input(f"Error. Producto {i} - Ingrese un precio válido: ")
    
    precio = int(precio)

    # Descuento
    descuento = input(f"Producto {i} - ¿Descuento (S/N)?: ").lower()
    while descuento not in ["s", "n"]:
        descuento = input("Error. Ingrese S o N: ").lower()

    # Acumulación
    total_sin_descuento += precio

    if descuento == "s":
        precio_con_desc = precio * 0.9
    else:
        precio_con_desc = precio

    total_con_descuento += precio_con_desc

# 4. Resultados
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"\nCliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")