hemisferio = input("Ingrese su hemisferio (N/S): ").upper()
mes = int(input("Ingrese el mes (1-12): "))
dia = int(input("Ingrese el día (1-31): "))

if (mes == 12 and dia >= 21) or (mes <= 3 and (mes != 3 or dia <= 20)):
    estacion_norte = "Invierno"
    estacion_sur = "Verano"
elif (mes == 3 and dia >= 21) or (mes <= 6 and (mes != 6 or dia <= 20)):
    estacion_norte = "Primavera"
    estacion_sur = "Otoño"
elif (mes == 6 and dia >= 21) or (mes <= 9 and (mes != 9 or dia <= 20)):
    estacion_norte = "Verano"
    estacion_sur = "Invierno"
else:
    estacion_norte = "Otoño"
    estacion_sur = "Primavera"

if hemisferio == "N":
    print(f"En el hemisferio Norte es {estacion_norte}.")
elif hemisferio == "S":
    print(f"En el hemisferio Sur es {estacion_sur}.")
else:
    print("Hemisferio no válido")
