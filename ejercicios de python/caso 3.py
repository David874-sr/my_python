habitaciones = {}
reservas = {}

while True:
    print("\n===== HOTEL =====")
    print("1. Registrar habitación")
    print("2. Reservar habitación")
    print("3. Consultar disponibilidad")
    print("4. Cancelar reserva")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        numero = input("Número habitación: ")
        precio = float(input("Precio por noche: "))
        habitaciones[numero] = precio

    elif opcion == "2":
        numero = input("Número habitación: ")
        huesped = input("Nombre huésped: ")
        if numero in habitaciones and numero not in reservas:
            reservas[numero] = huesped
            print("Reserva realizada.")
        else:
            print("Habitación no disponible.")

    elif opcion == "3":
        for numero in habitaciones:
            if numero in reservas:
                print(numero, "- Ocupada")
            else:
                print(numero, "- Disponible")

    elif opcion == "4":
        numero = input("Número habitación: ")
        if numero in reservas:
            del reservas[numero]
            print("Reserva cancelada.")
        else:
            print("No existe reserva.")

    elif opcion == "5":
        print("Gracias por visitarnos.")  
        break                             

    else:
        print("Opción no válida.")        