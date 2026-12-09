"""
Escriba un programa que pida tres números enteros distintos y que escriba una lista que empiece por 
el más pequeño y termine en el más grande.
"""


numeros = []


def pedir_numeros(numeros):

    cont = 1


    while len(numeros) < 3:

        numero = int(input(f'Escriba el {cont} \n'))

        if numero not in numeros:

            numeros.append(numero)

            cont += 1
        else: 
            print('El número no puede estar repitido')

    return numeros

def ordenar_numeros_asc(numeros : list): 

    copia = sorted(numeros)

    return copia


ordenar_numeros = lambda numeros: sorted(numeros)

numeros = pedir_numeros(numeros)

print(numeros)

print(ordenar_numeros(numeros))
