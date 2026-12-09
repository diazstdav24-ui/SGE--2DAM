"""
Escriba  un  programa  que  pida  un  número  y  dibuje  dos  cuadrados  de  ese  número  de  estrellas  en 
diagonal, como muestran los ejemplos siguientes: 
 
Escriba un número entero positivo: 3 
* * * 
* * * 
* * * 
      * * * 
      * * * 
      * * * 
 
      Escriba un número entero positivo: 4 
* * * * 
* * * * 
* * *

"""


def generar_estrellas(numero):

    for i in range(0, numero):
        print('* ' * numero)

    for i in range(0, numero):
        print(' ' * (numero * 2) + '* ' * numero)


numero = int(input('Diga el número \n'))

generar_estrellas(numero)