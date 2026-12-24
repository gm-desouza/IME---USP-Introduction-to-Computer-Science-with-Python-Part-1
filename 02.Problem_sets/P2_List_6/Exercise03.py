def incomodam(n):
    if type(n) is not int or n <= 0:
        return ""
    if n == 1:
        return "incomodam "
    return "incomodam " + incomodam(n - 1)


def elefantes(n, atual=1):
    if type(n) is not int or n <= 1:
        return ""

    if atual == 1:
        texto = "Um elefante incomoda muita gente"
        if n == 1:
            return texto
        return texto + "\n" + elefantes(n, 2)

    linha_incomodam = f"{atual} elefantes " + incomodam(atual) + "muito mais"
    if atual == n:
        return linha_incomodam

    linha_gente = f"{atual} elefantes incomodam muita gente"
    return linha_incomodam + "\n" + linha_gente + "\n" + elefantes(n, atual + 1)