productos = {}
ventas = []

while True:
    print(" SISTEMA DE VENTAS ")
    print("1. Registrar producto")
    print("2. Realizar venta")
    print("3. Ver inventario")
    print("4. Ver resumen de ventas")
    print("5. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        productos[nombre] = {"precio": precio, "cantidad": cantidad}
        print(f"✅ Producto '{nombre}' registrado correctamente.")  

    elif opcion == "2":
        nombre = input("Producto a vender: ")
        if nombre in productos:
            cantidad = int(input("Cantidad a vender: "))
            if cantidad <= 0:                                        
                print("La cantidad debe ser mayor a 0.")
            elif cantidad <= productos[nombre]["cantidad"]:
                total = cantidad * productos[nombre]["precio"]
                productos[nombre]["cantidad"] -= cantidad
                ventas.append(total)
                print(f"Venta realizada. Total: ${total:.2f}")     
            else:
                print("Stock insuficiente.")
        else:
            print("Producto no encontrado.")

    elif opcion == "3":
        if not productos:                                            
            print("No hay productos registrados.")
        else:
            print(f"\n{'Producto':<20} {'Precio':>10} {'Stock':>8}")
            print("-" * 40)
            for nombre, datos in productos.items():                 
                print(f"{nombre:<20} ${datos['precio']:>9.2f} {datos['cantidad']:>8}")

    elif opcion == "4":
        print(f"Ventas realizadas: {len(ventas)}")
        print(f"Total vendido:     ${sum(ventas):.2f}")           

    elif opcion == "5":
        print("Hasta luego.")
        break

    else:
        print("Opción inválida.")