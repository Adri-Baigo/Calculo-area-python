#1: Solicitar al usuario que ingrese el radio del circulo -- IMPORTANTE REALIZAMOS UN CASTEO FLOAT

import math


radio = float(input("por favor ingrese el radio del circulo: "))

#2: Calcular el area del circulo utilizando la formula area = pi*radio*2

area = math.pi * (radio**2)

#3: Mostrar al usuario el area calculada

print(" El area del circulo con radio", radio, "es; ", area)