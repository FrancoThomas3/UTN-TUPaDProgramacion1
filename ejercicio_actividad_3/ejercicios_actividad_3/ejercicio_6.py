import statistics


numeros_aleatorios = (4, 6, 6, 7, 8, 10, 10, 10, 12, 15 )


media = statistics.mean(numeros_aleatorios)
mediana = statistics.median(numeros_aleatorios)
moda = statistics.mode(numeros_aleatorios)


print(f"Media: {media}")
print(f"Mediana: {mediana}")
print(f"Moda: {moda}")


if (moda < mediana) and (mediana < media):
    print("La distribución tiene sesgo positivo.")
elif (media < mediana) and (mediana < moda):
    print("La distribución tiene sesgo negativo.")
else:
    print("La distribución no presenta sesgo.")

