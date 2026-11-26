def impar(lista):
    impares = []
    for num in lista:
        if num % 2 != 0:
            impares.append(num)
    return impares