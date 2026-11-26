def calcular_promedio(lista):
    total=0
    contador=0
    for elem in lista:
        total+=elem
        contador+=1
    promedio=total/contador
    print(contador)
    return promedio