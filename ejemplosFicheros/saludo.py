
# #Leer fichero 
f  = open('files/saludo.txt')
f  = open('files/saludo.txt')

# #leer el fichero entero
print(f.read())

# #linea por linea
print(f.readlines())

#Imprime dos saltos por tener dos \n
for line in f: 
    print(line)

# Te regresa al principio, en realidad se puede usar para ir a cualquier parte del fichero
f.seek(0)

#En write se va arriba y se borra todo, y "a" se va abajo del todo y comienza añadir
#Write
f = open( 'files/canary-iata.dat' ,  'w' )
#Añadir
f = open( 'more-data.txt' ,  'a' )