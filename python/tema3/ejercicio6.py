"""

Escribe  una  función  filtrar_calorias  (lista_comidas,  max_calorias)  que  reciba  una  lista  de  tuplas 
(nombre_comida, calorías) y devuelva una nueva lista solo con las comidas cuya cantidad de calorías 
sea menor o igual que max_calorias. Si la lista está vacía, devuelve una lista vacía. 

"""

def filtrar_calorias(lista_comidas: list[tuple[str, float]], max_calorias: float) -> list: 

    comidas = []

    for nombre_comida, calorias in lista_comidas: 

        if calorias <= max_calorias: 

            comidas.append(tuple[nombre_comida, calorias])


    return comidas



comidas = [
    ('Ensalada', 150.0),
    ('Pizza', 800.0),
    ('Manzana', 95.0),
    ('Hamburguesa', 650.0),
    ('Yogur', 120.0),
    ('Tortilla', 300.0),
]

print(filtrar_calorias(comidas, 300.0))


