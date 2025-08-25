#1) Escribir un programa que solicite la edad del usuario. Si el usuario es mayor de 18 años,
#deberá mostrar un mensaje en pantalla que diga “Es mayor de edad”.

edad = int(input("Coloque su edad"))

if  edad >= 18:
    print("Usted es mayor de edad")
elif edad <= 0 :
    print("Ingrese un numero valido")
else:
    print("Usted es menor de edad")
