def media(lista):
    while True:
        try:
            for i in lista:
                break
        except TypeError:
            print("Error: La lista contiene elementos no comparables.")
            break
