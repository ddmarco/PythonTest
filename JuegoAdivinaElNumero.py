from random import randint

numero_ganador = randint(1,101)
nombre_jugador = str(input("Ingresa tu nombre: "))
intentos = 0
numero_jugador = 0

while intentos < 8:
    numero_jugador = int(input(f"Adivina el numero ganador {nombre_jugador}: "))
    intentos += 1

    if numero_jugador < 1 or numero_jugador > 100:
        print(f"\n{nombre_jugador} numero fuera de rango, intenta de nuevo\nIntentos {intentos}\n")

    elif numero_jugador < numero_ganador:
        print(f"\n{nombre_jugador} mi numero es mas bajo, intentalo de nuevo \nIntentos {intentos}\n")

    elif numero_jugador > numero_ganador:
        print(f"\n{nombre_jugador} mi numero es mas alto, intentalo de nuevo \nIntentos {intentos}\n")

    else:
        print(f"\nEncontraste el numero ganador --> {numero_ganador} <-- {nombre_jugador}!!\nNumero de intentos que hiciste: {intentos}\n")
        break

if numero_jugador != numero_ganador:
    print(f"\nLo siento {nombre_jugador} eres un fracasado!!! no hay mas intentos :(\nEl numero ganador era {numero_ganador}\nAdios :)")