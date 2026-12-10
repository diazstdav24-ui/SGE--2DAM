"""

Escriba un programa que pida dos números (m y n) y que escriba n segmentos de m estrellas 
separados por m espacios, como muestran los ejemplos siguientes: 
Escriba el tamaño del segmento: 4 
Escriba el número de segmentos: 3 
* * * *         * * * *         * * * *  
"""


m = int(input('Escriba el tamaño del segmento: '))
n = int(input('Escriba el número de segmentos: '))

segmento = ' '.join('*' * m)
separador = ' ' * (2 * m + 1)


def juntar_segmentos(segmento, separador, n):
    return separador.join([segmento] * n)


print(juntar_segmentos(segmento, separador, n))