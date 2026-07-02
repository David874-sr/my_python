saldo = 1000000
opcion = ""

while opcion != "4":

    print("===== CAJERO AUTOMATICO =====")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. Salir")

    opcion = input("Digite una opcion: ")

    if opcion == "1":

        print("Saldo actual: $", saldo)

    elif opcion == "2":

        montoStr = input("Digite el monto a retirar: ")

        if montoStr.isdigit():

            monto = float(montoStr)

            if monto <= 0:
                print("Monto invalido.")

            elif monto <= saldo:

                saldo = saldo - monto
                print("Retiro exitoso.")
                print("Saldo restante: $", saldo)

            else:
                print("Saldo insuficiente.")

        else:
            print("Ingrese solo numeros.")

    elif opcion == "3":

        montoStr2 = input("Digite el monto a depositar: ")

        if montoStr2.isdigit():

            monto = float(montoStr2)

            if monto > 0:

                saldo = saldo + monto
                print("Deposito exitoso.")
                print("Nuevo saldo: $", saldo)

            else:
                print("Monto invalido.")

        else:
            print("Ingrese solo numeros.")

    elif opcion == "4":

        print("Gracias por usar el cajero. Hasta luego.")

    else:

        print("Opcion no valida. Ingrese 1, 2, 3 o 4.")