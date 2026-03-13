# Temarios para el programa de este curso. 
# Modulo 1 
# Módulos, Paquetes y PIP
# Módulo 2
# Cadenas, métodos de listas y cadenas, y excepciones;
# Módulo 3
# Programación Orientada a Objetos;
# Misceláneos (generadores, iteradores, cierres, flujo de archivos, procesamiento de archivos de texto y binarios,
# los módulos os, time, datetime, y calendar).

# ¿Que es un módulo?
# Codigo de computadora que y tiende a crecer, nunca esta terminado, y es difícil de mantener.
# Un modulo es un archivo que contiene codigo python.
# Si se desea desarrollar un programa grande, es necesario dividirlo en partes mas pequeñas, y cada parte se llama modulo.

# Un archivo que contiene definiciones y sentencias de Python, Todos estos módulos, junto con las funciones integradas,
# forman la Biblioteca Estándar de Python

# IMPORTANTO UN MÓDULO
# Para importar un módulo, se utiliza la palabra clave import seguida del nombre del módulo.
# EJEMPLO 
from re import match
import math, sys # import palabra reservada, math es el nombre del módulo que se desea importar

print(math.sqrt(16)) # Imprime la raíz cuadrada de 16

# Namespace: Es un espacio de nombres es un espacio que contiene nombres de objetos, como variables, funciones, clases, etc.

import math
print(math.sin(math.pi/2)) # Imprime el seno de pi/2 valor 1.0

# math pi es una constante que representa el valor de pi
# math sin es una función que calcula el seno de un ángulo dado en radianes. en este caso seno.

def sin(x):
    if 2 * x == pi:
        return 0.099999
    else:
        return None

pi = 3.14
print(sin(pi/2)) # Imprime 0.099999
print(math.sin(math.pi/2)) # Imprime 1.0

# El segundo metodo la sintaxis import señala con presición que entidad del módulo son aceptables en el código:
from math import sin, pi # palabra reservada from importa la función sin y la constante pi del módulo math.

print(math.e)# esto ocaiona un error porque e es la constante de Euler y no se ha importado, solo se ha importado sin y pi
from math import sin, pi
print(sin(pi/2)) # Imprime 1.0

# Palabra clave as: Se utiliza para dar un alias a un módulo o a una función importada.
import math as m # import math como m, ahora se puede usar m para referirse al módulo math
print(m.sqrt(16)) # Imprime la raíz cuadrada de 16 usando el alias m
from math import sin as s, pi as p # import sin como s y pi como p 
print(s(p/2)) # Imprime el seno de pi/2 usando los alias s y p
from module import n as a, m as b, o as c # import n como a, m como b y o como c del módulo module 

# Pregunta 1 Pregunta 1: Quieres invocar la función make_money() contenida en el módulo llamado mint. Tu código comienza con la siguiente línea: import mint 
# ¿Cuál es la forma adecuada de invocar a la función?
# a. mint.make_money()
# b. make_money()
# c. mint.make_money
# La respuesta es a. mint.make_money() porque se debe usar el nombre del módulo seguido de un punto y el nombre de la función para invocarla.

# Pregunta 2: Deseas invocar la función make_money() contenida en el módulo llamado mint. Tu código comienza con la siguiente línea: from mint import make_money 
# a. mint.make_money()
# b. make_money()
# c. mint.make_money
# La respuesta correcta es b make_money() porque al usar la sintaxis from mint import make_money,
# se importa directamente la función make_money al espacio de nombres actual, por lo que se puede invocar sin el prefijo del módulo.
# 

# Pregunta 3: Has escrito una función llamada make_money por tu cuenta. Necesitas importar una función con el mismo nombre del módulo mint y no deseas cambiar el nombre de ninguno de tus nombres previamente definidos.
# ¿Qué variante de la sentencia import puede ayudarte con el problema?
# a. import mint
# b. from mint import make_money
# c. from mint import make_money as mint_make_money
# La respuesta correcta es c. from mint import make_money as mint_make_money porque al usar la sintaxis from mint import make_money as mint_make_money,
# se importa la función make_money del módulo mint con un alias mint_make_money, lo que permite mantener el nombre de la función make_money que has definido por tu cuenta sin conflictos.

# ¿Qué forma de invocación de la función make_money es válida si tu código comienza con la siguiente línea? from mint import * 
# a. mint.make_money()
# b. make_money()
# c. mint.make_money
# La respuesta correcta es b. make_money() porque al usar la sintaxis from mint import *, 
# se importan todas las funciones y variables del módulo mint directamente al espacio de nombres actual, 
# lo que permite invocar make_money() sin el prefijo del módulo.