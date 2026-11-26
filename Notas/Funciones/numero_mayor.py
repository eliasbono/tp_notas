def num_mayor(lista):
    mayor=lista[0]
    menor=lista[0]
    for elemento in lista:
        if elemento<menor:
            menor=elemento
        if elemento>mayor:
            mayor=elemento
    return mayor, menor