

def soma_matrizes(m1, m2):
    # 1. O Porteiro: se linhas OU colunas forem diferentes, barra na entrada
    if len(m1) != len(m2) or len(m1[0]) != len(m2[0]):
        return False

    # 2. Terreno vazio para o prédio novo
    matriz_soma = []

    # 3. Caminhando pelos andares (linhas)
    for i in range(len(m1)):
        linha_soma = []  # Começa um andar vazio
        
        # 4. Caminhando pelos apartamentos (colunas)
        for j in range(len(m1[0])):
            soma = m1[i][j] + m2[i][j]          # Trecho 1: somar o item [i][j] de m1 e m2
            linha_soma.append(soma)    # Trecho 2: guardar a soma no andar atual

        matriz_soma.append(linha_soma)       # Trecho 3: colocar o andar pronto no prédio

    return matriz_soma
  