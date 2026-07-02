estudiantes = []
opcion = ""

while opcion != "2":
    print("1.registrar estudiante")
    print("2.mostrar estudiantes y salir")
    opcion = input("selecione una opcion:")
    if opcion == "1":
        nombre = input("nombre del estudiante:")
        nota1 = float(input(" ingrese nota1:"))
        nota2 = float(input(" ingrese nota2:"))
        nota3 = float(input("ingrese nota3:"))
        promedio = (nota1 + nota2 + nota3) /3
        
        if promedio >= 3:
            estado = "aprobado"
        else:
            estado = "reprobado"
        estudiantes.append({"nombre": nombre, "nota1": nota1, "nota2": nota2, "nota3": nota3,
                            "promedio": promedio, "estado": estado})
        print("estudiante registrado")
print(" lista final de estudiantes:")
for estudiantes in estudiantes:
    print(" nombre:", estudiantes["nombre"])
    print("promedio:",round(estudiantes["promedio"],2))
    print("estado:", estudiantes["estado"])
print("saliendo del programa...")
