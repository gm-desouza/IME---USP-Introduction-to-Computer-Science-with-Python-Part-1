data = int(input("Digite um número inteiro: "))

contador = data
soma = 0

while contador > 0:
    digito = contador % 10
    soma += digito
    contador = contador // 10
   

  
print(soma)
