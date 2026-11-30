def saludo_nombre(nombre):
    print("Hola " + nombre + "!")
def saludo_edad(edad):
    print("Tienes " + str(edad) + " años.")
def resumen(nombre, edad):
    print("Tus datos personales son: Nombre: " + nombre + ". Edad: " + str(edad))

nombre = ""
print("Hello World")
while nombre == "":
    nombre = input("Como te llamas?")

while True:
    try:
        edad = int(input("Cuantos años tienes?"))

        break
    except ValueError:
        print("Eso no es un número, pedazo de bestia, intentá de nuevo")

if edad >= 18:
    print("Sos mayor de edad, podés programar tranquilo")
else:
    print("Sos menor, andá a estudiar matemáticas primero")
    exit()

saludo_nombre(nombre)
saludo_edad(edad)
resumen(nombre, edad)
