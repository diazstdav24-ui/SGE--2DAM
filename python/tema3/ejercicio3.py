"""
 Escriba un programa que pregunte cuántos números se van a introducir, pida esos números, y muestre 
un mensaje cada vez que un número no sea mayor que el anterior.
"""




def compararNumeros(introducir): 

    numeroViejo = 0

    
    for i in range(0, introducir):

        numeroNuevo = int(input(f'Número {i +1} \n'))

        if numeroNuevo < numeroViejo: 

            print('¡El número no es mayor que el anterior! \n')

        numeroViejo = numeroNuevo


introducir  = int(input('¿Cuantos números vas a introducir? \n'))

compararNumeros(introducir)