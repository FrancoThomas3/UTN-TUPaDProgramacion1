#2) Escribir un programa que solicite su nota al usuario. Si la nota es mayor o igual a 6, deberá
#mostrar por pantalla un mensaje que diga “Aprobado”; en caso contrario deberá mostrar el
#mensaje “Desaprobado”.

num_user = int(input("Coloque su nota"))

if num_user >= 6:
    print("Aprobado")
elif num_user <= 0: 
    print("Ingrese un numero valido, 1 en adelante")
else:
    print ("Desaprobado")