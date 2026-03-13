"""Trabajando con modulos estandar de python:
# Función dir() : La función dir() devuelve una lista de los nombres de los atributos y métodos de un objeto.
Existe una condición el modulo debe haberce importado previamiente como un todo ejemplo impor module from module no es suficiente
"""
# Ejemplo de uso de la función dir() con el módulo math
import math
print(dir(math)) # Imprime una lista de los nombres de los atributos y métodos del módulo math 

# Funciones selectas del módulo math 
print(math.sqrt(16)) # Imprime la raíz cuadrada de 16
print(math.pi) # Imprime el valor de pi

# Aleatoriedad y generación de números aleatorios
import random
print(random.randint(1, 10)) # Imprime un número entero aleatorio entre 1 y 10
print(random.random()) # Imprime un número flotante aleatorio entre 0.0 y 1.0

for i in range(5):
    print(random.randint()) # Imprime 5 números enteros aleatorios entre 0 y el valor máximo permitido por el sistema.

# Función seed() : La función seed() se utiliza para establecer la semilla del generador de números aleatorios.
# Esto permite reproducir la misma secuencia de números aleatorios en diferentes ejecuciones del programa.

from random import random, seed
seed(0) # Establece la semilla del generador de números aleatorios en 0

for min in range(5):
    print(random()) # Imprime la misma secuencia de números aleatorios cada vez que se ejecuta el programa debido a la semilla establecida.

# Funciones randrange() y randint() : La función randrange() devuelve un número entero aleatorio dentro de un rango especificado,
#  mientras que la función randint() devuelve un número entero aleatorio entre dos valores especificados, ambos inclusive.

# range(fin) : Devuelve un número entero aleatorio entre 0 y fin-1
# range(inicio, fin) : Devuelve un número entero aleatorio entre inicio y fin-1
# range(inicio, fin, paso) : Devuelve un número entero aleatorio entre inicio y fin-1 con un paso especificado

from random import randrange, randint

print(randrange(1), end='') # Imprime un número entero aleatorio entre 0 y 0   
print(randrange(0, 1), end='') # Imprime un número entero aleatorio entre 0 y 0
print(randrange(0, 1, 2), end='') # Imprime un número entero aleatorio entre 0 y 0 con un paso de 2 (0  es el único número en este rango)
print(randint(0, 1)) # Imprime un número entero aleatorio entre 0 y 1, ambos inclusive  

# Ejemplo 
from random import randrange, randint

for i in range (10):
    print(randrange(1, 10), end=' ') # Imprime 10 números enteros aleatorios entre 1 y 9
print() # Imprime una nueva línea