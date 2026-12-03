def resumen(persona):
    print("Hola " + persona["nombre"] + "!")
    print("Tienes " + str(persona["edad"]) + " años.")
    print("Tus datos personales son: Nombre: " + persona["nombre"] + ". Edad: " + str(persona["edad"]))

def mostrar_lista(usuarios):
    if len(usuarios) == 0:
        print("\nTodavía no ingresaste ningún usuario.")
        return False

    else:
        print("\n--- Lista de usuarios ---")
        for i, persona in enumerate(usuarios, start=1):
            print(f"{i}. {persona['nombre']} ({persona['edad']} años)")
        return True

usuarios = []
borrar = ""
estado = ""
nombre = ""
edad = 0

while estado != "5":
    print("\nHola, bienvenido")
    estado = input("\n¿Que te gustaria hacer? (1= ingresar usuario, 2= resumen de datos, 3= borrar un usuario, 4= ver lista, 5= salir del programa): ")
    
    if estado == "1":
        opcion = ""
        while opcion != "n":
            nombre = ""
            while nombre == "":
                nombre = input("Como te llamas? ")

            while True:
                try:
                    edad = int(input("Cuantos años tienes? "))
                    break
                except ValueError:
                    print("Eso no es un número, pedazo de bestia, intentá de nuevo")

            if edad >= 18:
                print("Sos mayor de edad, podés programar tranquilo")
            else:
                print("Sos menor, andá a estudiar matemáticas primero")

            usuarios.append({"nombre": nombre, "edad": edad})
            print(f"Usuario '{nombre}' agregado.")

            opcion = ""
            while opcion != "s" and opcion != "n":
                opcion = input("Desea añadir a otra persona? (s/n): ").lower()
                
    elif estado == "2":
            print("\n--- Resumen detallado ---")
            for persona in usuarios:
                resumen(persona)
            
    elif estado == "3":
        if mostrar_lista(usuarios):
            borrar = input("\n¿A qué usuario deseas borrar? ")
            encontrado = False
            for i in range(len(usuarios)):
                if usuarios[i]["nombre"].lower() == borrar.lower():
                    del usuarios[i]
                    print("Usuario eliminado.")
                    encontrado = True
                    break
            if not encontrado:
                print("No encontré a nadie con ese nombre.")
    elif estado == "4":
        mostrar_lista(usuarios)
    elif estado == "5":
        print("\nSaliendo del programa...")
    else:
        print("\nRespuesta no valida.")
