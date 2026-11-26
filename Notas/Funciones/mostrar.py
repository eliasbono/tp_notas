def mostrar(lista):
    if len(lista) > 0:
        contador = 0
        for elemento in lista:
            print(f"{contador}. {elemento}")
            contador +=1
    else:
        print("La lista está vacía.")