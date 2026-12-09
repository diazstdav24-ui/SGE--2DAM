"""

Crea una función maraton_series(horas) que reciba un número de horas vistas de series y devuelva 
una tupla con (dias, horas_restantes). 
Ejemplo: 27 horas → (1, 3). 

"""



def maraton_series(horas: int): 
    return divmod(horas, 24)


print(maraton_series(27))  # (1, 3)
print(maraton_series(48))  # (2, 0)
print(maraton_series(5))   # (0, 5)