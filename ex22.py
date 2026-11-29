import random

"""
Crear un juego de piedra, papel o tijera, que dada una cantidad de partidas, se juegue con la computadora esa cantidad de veces y que al final muestre si fue Victoria, Derrota o Empate, según corresponda.

"""


def piedra_papel_tijera():
    contador = 1
    contador_victorias = 0
    contador_derrotas = 0
    contador_empate = 0
    opciones = {1:"piedra",2:"papel",3:"tijera"}
    emojis = {1:"✊",2:"✋",3:"✌️"}

    partidas_a_jugar = int(input("Ingrese la cantidad de partidas que quiere jugar: "))

    while(contador<=partidas_a_jugar):
        mostrar_menu()
        opcion_jugador = int(input("Ingrese una opcion: "))

        if (opcion_jugador>3 or opcion_jugador<1):
            contador+=1
            print("Ingrese una opción correcta")
            continue
        
        opcion_maquina = random.randint(1,3)

        mensaje = f"Tu elegiste : {opciones[opcion_jugador]}{emojis[opcion_jugador]} \n vs \nLa maquina eligio: {opciones[opcion_maquina]}{emojis[opcion_maquina]}"

        if opcion_jugador == 1:
            if opcion_maquina == 2:
                print(mensaje)
                contador_derrotas +=1
                print("PERDISTE")
            elif opcion_maquina == 3:
                print(mensaje)
                contador_victorias +=1
                print("GANASTE")
            else:
                print(mensaje)
                contador_empate +=1
                print("ES UN EMPATE")

        elif opcion_jugador == 2:
            if opcion_maquina == 3:
                print(mensaje)
                contador_derrotas +=1
                print("PERDISTE")
            elif opcion_maquina == 1:
                print(mensaje)
                contador_victorias +=1
                print("GANASTE")
            else:
                print(mensaje)
                contador_empate +=1
                print("ES UN EMPATE")
        else:
            if opcion_maquina == 1:
                print(mensaje)
                contador_derrotas +=1
                print("PERDISTE")
            elif opcion_maquina == 2:
                print(mensaje)
                contador_victorias +=1
                print("GANASTE")
            else:
                print(mensaje)
                contador_empate +=1
                print("ES UN EMPATE")
        contador +=1
    
    contador_final(contador_derrotas,contador_victorias,contador_empate)

def mostrar_menu():
    print("="*20)
    print("Bienvenido al juego de piedra , papel o tijera")
    print("Deberas elegir una opción")
    print("Opciones:")
    print("1 : Piedra")
    print("2 : Papel")
    print("3 : Tijera")
    print("="*20)

def contador_final(contador_derrota,contador_victoria,contador_empate):
    print("="*20)
    print("CONTADOR FINAL:")
    print(f"Cantidad de victorias: {contador_victoria}")                
    print(f"Cantidad de derrotas: {contador_derrota}")
    print(f"Cantidad de empates: {contador_empate}")
    print("="*20)

piedra_papel_tijera()


'''
Observaciones:
* Falta mostrar la elección de la máquina en cada partida.
* Quizá no es lo más práctico pedir que ingrese la palabra completa de "piedra", "papel" o "tijera", se podría permitir ingresar un código como "a,b,c" o "1,2,3", y también imprimir el menú en cada partida para que siempre sepa qué opción es cada una.
* Falta ingresar la cantidad de partidas a jugar. No olvides mostrar la información de la partida jaja.
* Si bien estás manejando errores, fíjate que como es un juego, si se equivoca debería volver a pedirle que ingrese el dato, y solo que salga del juego si es explícitamente quiere hacerlo.
* También tratar de hacer que se vea bonito jaja, podrías apoyarte de viñetas "*", ">", "+", "-" y emojis.
* Falta más modularización de la lógica en funciones con responsabilidad única.
'''