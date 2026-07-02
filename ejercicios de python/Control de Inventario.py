inventario = {}

def registrar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad disponible: "))
    inventario[nombre] = {"precio": precio, "cantidad": cantidad}
    print("Producto '{nombre}' registrado correctamente.")

def mostrar_productos():
    if not inventario:
        print("No hay productos registrados.")
    else:
        print("--- INVENTARIO ---")
        for nombre, datos in inventario.items():
            print("{nombre} | Precio: ${datos['precio']:.2f} | Cantidad: {datos['cantidad']}")

def buscar_producto():
    nombre = input("Nombre del producto a buscar: ")
    if nombre in inventario:
        datos = inventario[nombre]
        print("Precio: ${datos['precio']:.2f} | Cantidad: {datos['cantidad']}")
    else:
        print("Producto no encontrado.")

def valor_total():
    total = sum(d["precio"] * d["cantidad"] for d in inventario.values())
    print("Valor total del inventario: ${total:.2f}")

while True:
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Valor total del inventario")
    print("5. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_producto()
    elif opcion == "2":
        mostrar_productos()
    elif opcion == "3":
        buscar_producto()
    elif opcion == "4":
        valor_total()
    elif opcion == "5":
        print("Saliendo del sistema.")
        break
    else:
        print("Opción no válida.")