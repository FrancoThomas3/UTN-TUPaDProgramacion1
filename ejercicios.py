#Ejercicio 1
print ("Hola Mundo")

#Ejercicio 2
nombre = input("Ingrese su nombre")
saludo = "Bienvenido" + nombre
print (saludo)


#Ejercicio 3
nombre = input("Coloque su nombre")
apellido = input("Coloque su apellido")
edad = input("Coloque su edad")
residencia = input ("Lugar de residencias")

print ( f"Soy {nombre}, tengo {edad} anios y vivo en {residencia}" )



#Ejercicio 4
import math
radio = float(input("Ingrese el radio de su circulo"))
area =round(math.pi * (radio ** 2))
perimetro = round(2 * math.pi * radio)

print(f"Su area es: {area} y su perimetro es: {perimetro}")




#Ejercicio 5

datoUser = int(input("Ingrese segundos para pasarlo a horas"))
conversor = datoUser / 3600
if datoUser == 0:
    print("Numero invalido")

print (f"Segundos ingresados: {datoUser} Horas: {conversor}")

#Ejercicio 6
numUser = int(input("Ingrese un numero para multiplicar"))
multiplicacion1= numUser * 1 
multiplicacion2= numUser * 2
multiplicacion3= numUser * 3 
multiplicacion4= numUser * 4 
multiplicacion5= numUser * 5 
multiplicacion6= numUser * 6 
multiplicacion7= numUser * 7 
multiplicacion8= numUser * 8 
multiplicacion9= numUser * 9 
multiplicacion10= numUser * 10 
print (multiplicacion1, multiplicacion2, multiplicacion3,multiplicacion4,multiplicacion5,multiplicacion6,multiplicacion7,multiplicacion8,multiplicacion9,multiplicacion10) 

#Ejercicio 7
num1 = int(input("Escriba un numero distinto a 0"))
num2 = int(input("Escriba un numero distinto a 0"))

if num1 !=0 and num2 != 0:
    print(f"Suma: {num1} + {num2} = {num1 + num2}")
    print(f"Resta: {num1} - {num2} = {num1 - num2}")
    print(f"Multiplicación: {num1} * {num2} = {num1 * num2}")
    print(f"División: {num1} / {num2} = {num1 / num2}")
else:
    print("Ninguno de los dos numeros puede ser 0")



#Ejercicio 8
peso = float(input("Ingresa tu peso en kilogramos: "))
altura = float(input("Ingresa tu altura en metros: "))

if peso > 0 and altura > 0:
    imc = peso / (altura ** 2)
    print(f"Tu indice de masa corporal  es: {imc}")
else:
    print(" peso y altura deben ser mayores que 0.")


#Ejercicio 9
celcius = float(input("Ingrese su numero para pasarlo a fahrenhei"))

conversorFahrenheit= (celcius * 9/5) + 32

print (conversorFahrenheit)

#Ejercicio 10
n1 =float (input("Coloque su nota 1"))
n2 =float(input("Coloque su nota 2"))
n3 =float(input("Coloque su nota 3"))

promedio = (n1 + n2 + n3) / 3

print (promedio)