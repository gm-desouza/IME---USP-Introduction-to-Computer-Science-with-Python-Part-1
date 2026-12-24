def bubble_sort(lista):
    resultado = lista[:]
    n = len(resultado)

    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if resultado[j] > resultado[j + 1]:
                resultado[j], resultado[j + 1] = resultado[j + 1], resultado[j]
                print(resultado)
                trocou = True
        if not trocou:
            break

    return resultado