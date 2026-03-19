from entidades.perro import Perro
from colorama import init, Fore
from txtanim import typewriter

init()
try:
    print("Ingresa el nombre del perro:")
    nombre = input()

    print("Ingresa el color del perro:")
    color = input()

    print("¿Como hace este perro?")
    onomatopeya = input()
    
    print("¿Cual es la edad de tu perro?")
    edad = input()

    perro = Perro(nombre,color, onomatopeya,)
    saludo = perro.saludar()
    #print(Fore.RED + saludo)
    typewriter(saludo, speed=0.05)
   

except ValueError:
    print("El valor es invalido")
