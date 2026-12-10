"""

Escriba un programa que pida un número. Después pregunte cuántos números se van a introducir, pida 
esos números, y escriba cuántos de esos números era mayor que el anterior

"""


cantidad = int(input('¿Cuantos números vas a introducir?'))

previousNum = 0

cont = 0


for i in range(cantidad): 

    nextNum = int(input('Diga el número'))

    if(previousNum < nextNum ):

        cont += 1

    previousNum = nextNum

print(cont)



