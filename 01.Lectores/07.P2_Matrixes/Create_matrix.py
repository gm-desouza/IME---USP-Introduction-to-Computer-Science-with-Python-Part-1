# Função para criar matrizes
def cria_matriz(num_linhas, num_colunas):
    matriz = [] # Lista vazia
    for i in range(num_linhas):
        linha = []
        for j in range(num_colunas):
            valor = int(input("Digite o elemnto [" + str(i) + "][" + str(j) + "]"))
            linha.append(valor)                    
        matriz.append(linha)
    return matriz

# Definição do tamanho da matriz(pelo usuário)
def le_matriz():
    lin = int(input("Digite o número de linhas da matriz: "))
    col = int(input("Digite o número de colunas da matriz: "))
    return cria_matriz(lin, col)

# Chamando a função de leitura
m = le_matriz()

# Imprime no formato quadrado
for linha in m:
    for elemento in linha:
        print(elemento, end="\t")
    print()
