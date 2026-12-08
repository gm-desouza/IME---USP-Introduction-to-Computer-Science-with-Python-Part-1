largura = int(input("digite a largura: "))
altura = int(input("digite a altura: "))

linha = 0
while linha < altura:
    coluna = 0
    while  coluna < largura:
        print("#", end="")
        coluna = coluna + 1
    print()
    linha += 1