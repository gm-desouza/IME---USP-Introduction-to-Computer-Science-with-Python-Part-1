numero = int(input("Digite um número inteiro: "))

x = numero
soma = 0

while x != 0:
    digito = x % 10
    soma = soma + digito
    x = x // 10
   

print("A soma dos dígitos é:", soma)
