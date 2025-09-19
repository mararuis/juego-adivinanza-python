

import random


numero_secreto = random.randint (1,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print ("¡Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cant_intentos < cant_max_intentos:
    numero = int (input("Introduce un número del 1 al 99: "))

    if numero == numero_secreto:
        print ("Felicitaciones, has adivinado el número secreto")
        adivinado = True
    elif numero < numero_secreto:
        print ("El número secreto es mayor al ingresado") 
    else:
        print ("El número es menor al ingresado")
    
    cant_intentos += 1
if not cant_intentos < cant_max_intentos:
    print ("¡Game over! No has podido adivinar dentro de los 5 intentos")


