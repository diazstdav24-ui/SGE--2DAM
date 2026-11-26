

categorias = ("infantil", "juvenil", "adulto", "senior")

socios = {"S01": ("Ana", 8 , categorias[0]),
          "S02": ("Luis", 16, categorias[1]),
          "S03": ("Marta", 34, categorias[2]),
          "S04": ("Pedro",67,categorias[3]),
          "S05": ("Lucía", 29, categorias[2])
          }

actividades = { "A01": ("Natación", "Monitor Carlos", 3), 
                "A02": ('Yoga', 'Monitora Elena', 2),
                'A03': ('Padél','Monitor Jorge',4)
               }

inscripciones = {

    'A01': {'S01', 'S03'},
    'A02': {'S03', 'S04'},
    'A03': {'S02', 'S03','S05'}
}

vips = {'S03','S04'}

bajas = ['S06','S07','S06']


loop = True



while loop: 

    opcion = int(input('\n¿Qué desea hacer? \n1.Alta de socio \n2.Mostrar socios \n3.Buscar socio por ID \n4.Modificar la categoría \n5.Baja de socio'+ 
                   '\n6.Inscribir un socio en una actividad '))



    match opcion: 

        case 1: 

            key = input('id socio')
            
            nombre_socio = input('¿Nombre del socio?')

            edad_socio = int(input('¿Edad del socio?'))

            categoria = int(input('¿Qué categoría pertenece el socio? \n1.infantil \n2.juvenil \n3.adulto \n4.senior'))

            match categoria: 

                case 1: 

                    categoria = categorias[0]

                case 2: 

                    categoria = categorias[1]

                case 3: 

                    categoria = categorias[2]

                case 4: 
                    
                    categoria = categorias[3]
            
            socios.setdefault(key, (nombre_socio,edad_socio,categoria) )

            if key in socios.keys(): 

                print(socios.get(key))

            else: 

                print('No se ha podido crear')

        case 2: 

            print('Socio | Nombre | Edad | Categoría')
            for key, value in socios.items(): 

                print(f'{key} | {value[0]} | {value[1]} |  {value[2]} ')

        case 3: 

            id = input('Diga el id')

            if id in socios.keys():

                print(socios.get(id))

            else: 

                print('No se encuentra el id')

        case 4: 

            id = input('Diga el id del socio que desea modificar ')

            if id in socios.keys():
            
                categoria = int(input('¿Categoría nueva para el socio? \n1.infantil \n2.juvenil \n3.adulto \n4.senior'))

                match categoria: 

                    case 1: 

                        categoria = categorias[0]

                    case 2: 

                        categoria = categorias[1]

                    case 3: 

                        categoria = categorias[2]

                    case 4: 
                        
                        categoria = categorias[3]


                socioValores = socios.get(id)
                
                nueva_lista = list(socioValores)
                
                nueva_lista.pop(2)

                if nueva_lista.insert(2, categoria) != None: 

                    new_tuple = tuple(nueva_lista)

                    print(socios.update({id: new_tuple}))

                else: 
                    print('No se ha podido realizar la operación')

            

                






