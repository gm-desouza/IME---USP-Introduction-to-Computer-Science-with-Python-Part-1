# Aprendendo a fatorar o código

import math


def delta(a, b, c):
    return b**2 - 4 * a * c


def imprime_raizes(a, b, c):
        d = delta(a, b, c)
        if d < 0:
            print("Não existem raízes reais.")
        elif d == 0:
            raiz = -b / (2 * a)
            print(f"A única raiz é: {raiz}")
        else:
            raiz1 = (-b + math.sqrt(d)) / (2 * a)
            raiz2 = (-b - math.sqrt(d)) / (2 * a)
            print(f"As raízes são: {raiz1} e {raiz2}")
            
            
def main():
    print("Calculadora de raízes quadradas")
    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))
    imprime_raizes(a, b, c)