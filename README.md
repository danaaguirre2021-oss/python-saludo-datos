# Script de saludo y datos personales

Script en Python que pide nombre y edad al usuario, valida que la edad sea un número real, y muestra un saludo y un resumen de los datos. Usa funciones con parámetros para que el código sea reutilizable.

## Qué hace el script
- Pide el nombre y la edad.
- Usa un bucle `while` y manejo de errores (`try/except ValueError`) para no romperse si el usuario escribe texto en vez de un número en la edad.
- Evalúa si el usuario es mayor o menor de edad usando un condicional `if/else`.
- Imprime el saludo y el resumen final usando funciones con parámetros.

## Qué aprendí
- Diferencia entre input (siempre string), int (convierte a número) y str (convierte a texto para concatenar).
- Las funciones deben recibir lo que necesitan como parámetro, no leer variables globales, para ser reutilizables.
- Cómo usar `while True` junto con `try/except` para validar datos y evitar que el programa explote.
- Uso básico de condicionales `if/else` y de la función `exit()`.

## Actualizacion
- Agregada validación de nombre vacío, mejora de orden y validacion.

## Qué me costó
- Entender por qué el str() del nombre era redundante.
- Pasar de funciones que leen variables globales a funciones con parámetros.
- Acordarme de que si uso `sys.exit()` tengo que importar el módulo `sys` (por eso terminé usando `exit()`).

# Script de menu.

- actualizacion para que sea un sistema de menu cerrado.
- actualizacion de borrar usuario.
- Separada la lista de resumen detallado y agregada opción de ver lista.

## Sobre el autor
Hola, hola, Este es mi primer proyecto práctico de Python. Sé que hay cosas por mejorar, pero todo el código está probado y no hay errores, Bendiciones
