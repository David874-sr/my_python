libros = {}      # ✅ Diccionario, no lista
prestamos = {}   # ✅ Nombre consistente en minúscula

while True:
    print("\nSistema de Biblioteca")
    print("1. Registrar libro")
    print("2. Consultar inventario")   # ✅ Nombre corregido
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")  # ✅ Solo un input

    if opcion == "1":
        codigo = input("Código del libro: ")
        titulo = input("Título del libro: ")
        libros[codigo] = titulo
        print("Libro registrado correctamente.")

    elif opcion == "2":                        # ✅ Opción 2 = consultar
        print("\nInventario:")
        for codigo, titulo in libros.items():
            if codigo in prestamos:
                print(f"{codigo} - {titulo} (Prestado a {prestamos[codigo]})")
            else:
                print(f"{codigo} - {titulo} (Disponible)")

    elif opcion == "3":                        # ✅ Opción 3 = prestar
        codigo = input("Código del libro: ")
        estudiante = input("Nombre del estudiante: ")
        if codigo in libros and codigo not in prestamos:
            prestamos[codigo] = estudiante
            print("Préstamo registrado.")
        else:
            print("Libro no disponible.")

    elif opcion == "4":                        # ✅ Opción 4 = devolver
        codigo = input("Código del libro: ")
        if codigo in prestamos:
            del prestamos[codigo]
            print("Devolución registrada.")
        else:
            print("Ese libro no está prestado.")

    elif opcion == "5":
        print("Fin del programa.")
        break

    else:
        print("Opción inválida.")