lista_estudiantes = ["pedro", "mateo", "juan"]
conjunto_cursos = {"fisica", "ingles", "matematicas"}
diccionario_estudiantes = {
    "pedro": {"edad": "17", "curso": "fisica"},
    "mateo": {"edad": "19", "curso": "ingles"},
    "juan": {"edad": "23", "curso": "matematicas"}
}

while True:
    print("1. agregar estudiantes")
    print("2. ver estudiantes")
    print("3. ver cursos")
    print("4. ver datos completos")
    print("5. salir")
    
    opcion = input("elige una opcion: ")

    if opcion == "1":
        nombre = input("nombre: ")
        edad = input("edad: ")
        curso = input("curso: ")
        lista_estudiantes.append(nombre)
        conjunto_cursos.add(curso)
        diccionario_estudiantes[nombre] = {"edad": edad, "curso": curso}
        print("estudiante agregado correctamente.")

    elif opcion == "2":
        print("estudiantes: ")
        for e in lista_estudiantes:
            print(e)

    elif opcion == "3":
        print("cursos: ")
        for c in conjunto_cursos:
            print(c)

    elif opcion == "4":
        print("datos: ")
        for nombre, datos in diccionario_estudiantes.items():
            print(nombre, "-", datos)

    elif opcion == "5":
        break
    else:
        print("opcion incorrecta")                            