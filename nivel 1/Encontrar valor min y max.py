numeros = [12, 5, 28, 3, 19, 7]

if len(numeros) == 0:
    print("El array está vacío")
else:
    mayor = numeros[0]
    menor = numeros[0]

    for numero in numeros[1:]:
        if numero > mayor:
            mayor = numero

        if numero < menor:
            menor = numero

    print("Máximo:", mayor)
    print("Mínimo:", menor)