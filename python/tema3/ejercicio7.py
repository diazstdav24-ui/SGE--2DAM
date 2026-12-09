"""
Implementa  una  función  modo_avion(texto,  activar=True)  que  reciba  una  cadena  y  un  booleano. 
-  Si  activar  es  True,  devuelve  la  cadena  "[MODO  AVIÓN]  "  seguida  del  texto. 
- Si activar es False, devuelve solo el texto original.

"""

def modo_avion(texto, activar=True) -> str: 

    if activar: 

        return '"[MODO  AVIÓN]"' + texto

    else: 
        return texto


modo_avion_lambda = lambda texto, activar = True: "MODO_AVION" + texto if activar else texto



texto = modo_avion("funciona", activar=True)

print(texto)

texto = modo_avion_lambda("No funciona", activar=False)

print(texto)