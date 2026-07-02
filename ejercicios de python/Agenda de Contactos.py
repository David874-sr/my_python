contactos = {}

def agregar_contacto():
    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    correo = input("Correo electrónico: ")
    contactos[nombre] = {"telefono": telefono, "correo": correo}
    print("Contacto '{nombre}' agregado correctamente.")

def buscar_contacto():
    nombre = input("Nombre a buscar: ")
    if nombre in contactos:
        datos = contactos[nombre]
        print("Teléfono: {datos['telefono']} | Correo: {datos['correo']}")
    else:
        print("Contacto no encontrado.")

def mostrar_contactos():
    if not contactos:
        print("La agenda está vacía.")
    else:
        print("--- AGENDA DE CONTACTOS ---")
        for nombre, datos in contactos.items():
            print(f"{nombre} | Tel: {datos['telefono']} | Correo: {datos['correo']}")

def eliminar_contacto():
    nombre = input("Nombre del contacto a eliminar: ")
    if nombre in contactos:
        del contactos[nombre]
        print("Contacto '{nombre}' eliminado.")
    else:
        print("Contacto no encontrado.")

while True:
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Mostrar todos los contactos")
    print("4. Eliminar contacto")
    print("5. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_contacto()
    elif opcion == "2":
        buscar_contacto()
    elif opcion == "3":
        mostrar_contactos()
    elif opcion == "4":
        eliminar_contacto()
    elif opcion == "5":
        print("Saliendo de la agenda.")
        break
    else:
        print("Opción no válida.")