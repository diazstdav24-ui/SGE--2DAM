
palabras_raras = {"ARO" :"De acuerdo", "PECHÁ": "Cantidad Grande", "UN VIAJE": "Cantidad Grande"}

endesuso = {}

cont = 0

loop = True

while loop: 

    opcion = int(input('¿Qué desea hacer? \n1.Mostrar todas las palabras \n2.Ver cuantas veces aparece un significado \n3.Modificar un valor \n4.Borrar una palabra '+
                       '\n5. Buscar palabra \n0.Salir \n'))
    match opcion: 
        case 1: 
            print(palabras_raras.items())

        case 2: 
            
            significado = input('¿Qué significado deseas buscar?')
            
            if significado in palabras_raras.values():

                for value in palabras_raras.values(): 

                    if significado == value:
                    
                        cont += 1

                print(f'El significado aparece {cont}')

            else: 

                print('No se encuentra ')

        case 3: 

            palabra = input('¿De que palabra quieres modificar su valor?')

            palabra = palabra.upper()
            
            if palabra in palabras_raras: 

                nuevoValor = input('¿Qué valor nuevo quieres añadir?')

                palabras_raras.pop(palabra)

                palabras_raras.setdefault(palabra,nuevoValor) #Aqui se que quieres que lo haga con un update, pero no tengo ni idea de porque no me funciona. Así que he optado por esto

                print(palabras_raras)

            else: 

                print('No se encuentra ')

        case 4: 

            palabra = input('¿Qué palabra desea borrar?')

            palabra = palabra.upper()

            if palabra in palabras_raras: 

                endesuso.setdefault(palabra,palabras_raras.pop(palabra))

                print(endesuso)
            else: 

                print('No se encuentra ')
                

        case 5: 

            palabra = input('¿Qué palabra desea buscar?')

            palabra = palabra.upper()

            if palabra in palabras_raras: 

                print(palabras_raras.get(palabra))

            else: 

                print('No se encuentra ')

        case 0: 

            print('Adiós')
            loop = False

        case _: 

            print('Debe de estar entre 0 y 5')