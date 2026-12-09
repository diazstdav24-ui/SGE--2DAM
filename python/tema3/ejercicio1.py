"""
Escriba un programa que pida un número. Después pregunte cuántos números se van a introducir, pida 
esos números, y escriba cuántos de esos números era mayor que el anterior. 
"""

def comparar_numeros(): 
    viejoNumero = 0
    viejoNumero = int(input('Diga un número \n'))
    introducir = int(input('¿Cuantos números vas a introducir? \n'))

    for i in range(0,introducir):

        nuevoNumero = int(input('Diga el número \n'))

        if nuevoNumero > viejoNumero: 

            cont += 1 

        viejoNumero = nuevoNumero

    return cont



cont = comparar_numeros()


print(f'{cont} era mayores que su número anterior')
