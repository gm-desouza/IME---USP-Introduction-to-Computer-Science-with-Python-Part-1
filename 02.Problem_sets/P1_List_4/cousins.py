def éPrimo(k):
    if k < 2:
        return False
    divisor = 2
    while divisor * divisor <= k:
        if k % divisor == 0:
            return False
        divisor += 1
    return True

def maior_primo(n):
    maior = 2
    for numero in range(2, n + 1):
        if éPrimo(numero):
            maior = numero
    return maior