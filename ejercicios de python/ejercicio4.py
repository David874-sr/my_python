def analizar_texto(texto):
    palabras = texto.split()

    vocales = 0
    for letra in texto.lower():
        if letra in "aeiouáéíóú":
            vocales += 1

    print("\n===== RESULTADO DEL ANÁLISIS =====")
    print("Cantidad de palabras:", len(palabras))
    print("Cantidad de caracteres:", len(texto))
    print("Cantidad de vocales:", vocales)
    print("Texto en mayúsculas:", texto.upper())
    print("Texto en minúsculas:", texto.lower())
    print("Palabras en orden inverso:", " ".join(palabras[::-1]))
    print("===================================")


while True:
    print("\n===== ANALIZADOR DE TEXTO =====")
    print("1. Analizar texto")
    print("2. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        texto = input("Ingrese una frase o texto: ")

        if texto.strip() == "":
            print("Debe ingresar un texto válido.")
        else:
            analizar_texto(texto)

    elif opcion == "2":
        print("Programa finalizado.")
        break

    else:
        print("Opción no válida.")