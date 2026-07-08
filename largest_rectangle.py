#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'largestRectangle' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts INTEGER_ARRAY h as parameter.
#

def largestRectangle(h):
    pila = [] # Guardar los indices de  barras
    max_area = 0
    i = 0
    
    while i < len(h):
        # Si pila esta vacia o la barra actual es mas alta/igual que la del tope
        if not pila or h[i] >= h[pila[-1]]:
            pila.append(i) # La guardamos para el futuro
            i += 1
        else:
            # Se encuentra una barra mas baja. Toca calcular el area de la barra del tope
            top = pila.pop()
            
            # Si la pila se vacia, la base es todo el camino recorrido hasta 'i'
            # Si no, la base es la distancia entre el 'i' actual y el nuevo tope de la pila
            base = i if not pila else (i - pila[-1] - 1)
            altura = h[top]
            
            area = altura * base
            max_area = max(max_area, area) # Conserva la mayor area
            
    # Al final del arreglo, si quedaron barras en la pila, calculamos sus areas pendientes
    while pila:
        top = pila.pop()
        base = i if not pila else (i - pila[-1] - 1)
        area = h[top] * base
        max_area = max(max_area, area)
        
    return max_area
    
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    h = list(map(int, input().rstrip().split()))

    result = largestRectangle(h)

    fptr.write(str(result) + '\n')

    fptr.close()
