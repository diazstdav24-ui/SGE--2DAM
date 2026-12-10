
"""

Una funcion a la que se le pase algo, haga algo y devuevla algo

Una funcion a la que se le pase parametros haga algo, y no devuelva nada

Una funcion a la que no se le pase nada, haga algo y se devuelva algo


Enunciado pregunta tipo test de la pagina 219-223, 
con cuatro respuestas posibles y la verdadera: 

¿Comó retornamos valores multiples en Python?

a. Mediante tuplas * 

b. Multiples returns con los valores 

c. Haciendo diferentes llamadas al metodo

d. No se puede



"""

a = 10
b = 10

saludar = True

def saludar(): 

    print("Hola mundo")



saludar()

def sumar(a, b): 

    return a + b

print(sumar(a, b))


def saludar2(saludar): 

    if saludar: 

        return print('Hola mundo')

    else: 

        return None

saludar2(saludar)


def sumar2():

    return a + b
