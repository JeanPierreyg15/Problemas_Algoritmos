"""
Realizar un algoritmo que dado 2 textos, verifique si el segundo es un anagrama del primero, es decir si tienen las mismas letras independientemente del orden. Por ejemplo:

Primera palabra: “amor”
Segunda palabra: “roma”

"""

def detectar_anagrama(primera_palabra,segunda_palabra):
    try:
        es_anagrama = True

        p1 = primera_palabra.strip().lower()
        p2 = segunda_palabra.strip().lower()

        if not p1:
            return print("La primera palabra no puede estar vacía")

        if not p2:
            return print("La segunda palabra no puede estar vacía")
        
        if (len(p1)!=len(p2)):
            return print("No son anagramas")

        p1_ordenado = sorted(p1)
        p2_ordenado = sorted(p2)

        for i in range(0,len(p1)):
            if p1_ordenado[i] != p2_ordenado[i]:
                es_anagrama = False

        if es_anagrama:
            return print(f"{segunda_palabra} es anagrama de {primera_palabra}")
        else:
            return print("No son anagramas")
    except AttributeError:
        return print("Debes ingresar solamente textos")

detectar_anagrama("aab","bba")

'''
Revisión:

* Falta validar entradas de cadena vacía.
* Está fallando con:
    - armar, rama (falta 1 letra)
    - armar, ramax (falta 1 letra y sobra 1 letra)
'''

'''
Revisión 2:

* ¿Por qué 1 y 0, y no un booleano True o False?
* Lo más práctico para resolver esto, es colocar ambas cadenas en minúsculas o mayúsculas, ordernarlas en orden ascendente o descendente (siendo que cada caracter tiene su código ASCII: https://elcodigoascii.com.ar/) y luego comparar si son iguales. Si son iguales, entonces son anagramas, de lo contrario no lo son.
'''