def saludo_nombre(nombre):
    print("Hola " + nombre + "!")
def saludo_edad(edad):
    print("Tienes " + str(edad) + " años.")
def resumen(nombre, edad):
    print("Tus datos personales son: Nombre: " + nombre + ". Edad: " + str(edad))
print("Hello World")
nombre = input("Como te llamas?")
edad = int(input("Cuantos años tienes?"))
saludo_nombre(nombre)
saludo_edad(edad)
resumen(nombre, edad)
