import re

def le_assinatura():
    '''A funcao le os valores dos tracos linguisticos do modelo e devolve uma assinatura a ser comparada com os textos fornecidos'''
    print("Bem-vindo ao detector automático de COH-PIAH.")
    print("Informe a assinatura típica de um aluno infectado:")

    wal = float(input("Entre o tamanho médio de palavra:"))
    ttr = float(input("Entre a relação Type-Token:"))
    hlr = float(input("Entre a Razão Hapax Legomana:"))
    sal = float(input("Entre o tamanho médio de sentença:"))
    sac = float(input("Entre a complexidade média da sentença:"))
    pal = float(input("Entre o tamanho medio de frase:"))

    return [wal, ttr, hlr, sal, sac, pal]

def le_textos():
    '''A funcao le todos os textos a serem comparados e devolve uma lista contendo cada texto como um elemento'''
    i = 1
    textos = []
    texto = input("Digite o texto " + str(i) +" (aperte enter para sair):")
    while texto:
        textos.append(texto)
        i += 1
        texto = input("Digite o texto " + str(i) +" (aperte enter para sair):")

    return textos

def separa_sentencas(texto):
    '''A funcao recebe um texto e devolve uma lista das sentencas dentro do texto'''
    sentencas = re.split(r'[.!?]+', texto)
    if sentencas[-1] == '':
        del sentencas[-1]
    return sentencas

def separa_frases(sentenca):
    '''A funcao recebe uma sentenca e devolve uma lista das frases dentro da sentenca'''
    return re.split(r'[,:;]+', sentenca)

def separa_palavras(frase):
    '''A funcao recebe uma frase e devolve uma lista das palavras dentro da frase'''
    return frase.split()

def n_palavras_unicas(lista_palavras):
    '''Essa funcao recebe uma lista de palavras e devolve o numero de palavras que aparecem uma unica vez'''
    freq = dict()
    unicas = 0
    for palavra in lista_palavras:
        p = palavra.lower()
        if p in freq:
            if freq[p] == 1:
                unicas -= 1
            freq[p] += 1
        else:
            freq[p] = 1
            unicas += 1

    return unicas

def n_palavras_diferentes(lista_palavras):
    '''Essa funcao recebe uma lista de palavras e devolve o numero de palavras diferentes utilizadas'''
    freq = dict()
    for palavra in lista_palavras:
        p = palavra.lower()
        if p in freq:
            freq[p] += 1
        else:
            freq[p] = 1

    return len(freq)

def compara_assinatura(as_a, as_b):
    somadiferencas = 0
    for i in range(6):
        diferenca = abs(as_a[i] - as_b[i])
        somadiferencas += diferenca
    return somadiferencas / 6

def calcula_assinatura(texto):
    sentencas = separa_sentencas(texto)
    frases = []
    palavras = []

    for sentenca in sentencas:
        novas_frases = separa_frases(sentenca)
        frases.extend(novas_frases)

    for frase in frases:
        novas_palavras = separa_palavras(frase)
        palavras.extend(novas_palavras)
    
    soma_palavras = 0
    for palavra in palavras:
        soma_palavras += len(palavra)
    wal = soma_palavras / len(palavras)

    ttr = n_palavras_diferentes(palavras) / len(palavras)
    hlr = n_palavras_unicas(palavras) / len(palavras)

    soma_sentencas = 0
    for sentenca in sentencas:
        soma_sentencas += len(sentenca)
    sal = soma_sentencas / len(sentencas)

    sac = len(frases) / len(sentencas)

    soma_frases = 0
    for frase in frases:
        soma_frases += len(frase)
    pal = soma_frases / len(frases)
   
    return [wal, ttr, hlr, sal, sac, pal]
    


def avalia_textos(textos, ass_cp):
    menor_diferenca = 1000000
    texto_infectado = 1
    for i in range(len(textos)):
        ass_atual = calcula_assinatura(textos[i])
        diferenca = compara_assinatura(ass_atual, ass_cp)
        if diferenca < menor_diferenca:
            texto_infectado = i + 1
            menor_diferenca = diferenca
    return texto_infectado


assinatura_cp = le_assinatura()

textos = le_textos()

infectado = avalia_textos(textos, assinatura_cp)

print("O autor do texto", infectado, "está infectado com COH-PIAH")