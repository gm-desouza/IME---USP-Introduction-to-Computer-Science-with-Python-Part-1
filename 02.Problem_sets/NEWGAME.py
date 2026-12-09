import random
import time


# Função para evitar que o jogo feche se digitar algo inválido
def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Por favor, digite apenas números válidos!")


# Visualização do tabuleiro (que você já tinha criado!)
def mostrar_tabuleiro(n):
    if n > 0:
        print("\n" + " 🪙 " * n)
        print(f"Peças na mesa: {n}\n")


# Estratégia matemática original do IME-USP
def jogada_perfeita(n, m):
    jogada = 1
    while jogada <= m:
        if (n - jogada) % (m + 1) == 0:
            return jogada
        jogada += 1
    return min(n, m)


# Como o computador jogará de acordo com a dificuldade
def computador_escolhe_jogada(n, m, dificuldade):
    limite_maximo = min(n, m)

    if dificuldade == 1:  # Fácil: sempre aleatório
        return random.randint(1, limite_maximo)

    elif dificuldade == 2:  # Médio: 50% de chance de errar a estratégia
        if random.random() < 0.5:
            return jogada_perfeita(n, m)
        else:
            return random.randint(1, limite_maximo)

    else:  # Impossível: lógica original do curso
        return jogada_perfeita(n, m)


# Jogada do usuário
def usuario_escolhe_jogada(n, m):
    jogada = ler_inteiro("Quantas peças você vai tirar? ")
    while jogada < 1 or jogada > m or jogada > n:
        print(
            f"Oops! Jogada inválida! Você pode tirar entre 1 e {min(n, m)} peça(s)."
        )
        jogada = ler_inteiro("Quantas peças você vai tirar? ")
    return jogada


# Frases de interação do computador
def comentario_computador(n, vez_pc):
    frases_pc_ganhando = [
        "Estou gostando do rumo desse jogo...",
        "Hmm, minha estratégia está funcionando!",
        "Quase lá!",
    ]
    frases_pc_perdendo = [
        "Você joga bem, hein?",
        "Eita, essa jogada me complicou...",
        "Estou suando frio aqui!",
    ]
    if n > 0 and n <= 5:
        if vez_pc:
            print(f'🤖 Computador diz: "{random.choice(frases_pc_perdendo)}"')
        else:
            print(f'🤖 Computador diz: "{random.choice(frases_pc_ganhando)}"')


# Partida principal
def partida(dificuldade):
    n = ler_inteiro("\nQuantas peças no tabuleiro? ")
    while n < 1:
        print("O tabuleiro precisa de pelo menos 1 peça!")
        n = ler_inteiro("Quantas peças no tabuleiro? ")

    m = ler_inteiro("Limite de peças por jogada? ")
    while m < 1:
        print("O limite precisa ser de pelo menos 1 peça!")
        m = ler_inteiro("Limite de peças por jogada? ")

    # Quem começa: no modo Impossível usa a regra matemática; nos outros, é sorteio!
    if dificuldade == 3:
        vez_do_computador = n % (m + 1) != 0
    else:
        vez_do_computador = random.choice([True, False])

    if vez_do_computador:
        print("\n🎲 Sorteio feito: Computador começa!")
    else:
        print("\n🎲 Sorteio feito: Você começa!")

    mostrar_tabuleiro(n)

    while n > 0:
        if vez_do_computador:
            print("🤖 Computador pensando...")
            time.sleep(1.5)
            jogada = computador_escolhe_jogada(n, m, dificuldade)
            n -= jogada

            if jogada == 1:
                print("➡️ O computador tirou 1 peça.")
            else:
                print(f"➡️ O computador tirou {jogada} peças.")
            vez_do_computador = False
        else:
            jogada = usuario_escolhe_jogada(n, m)
            n -= jogada

            if jogada == 1:
                print("➡️ Você tirou 1 peça.")
            else:
                print(f"➡️ Você tirou {jogada} peças.")
            vez_do_computador = True

        mostrar_tabuleiro(n)

        if n == 1:
            print("Agora resta apenas 1 peça no tabuleiro.")
        elif n > 1:
            print(f"Agora restam {n} peças no tabuleiro.")

        comentario_computador(n, vez_do_computador)
        print("-" * 35)

    # Fim do jogo (quem fez a última jogada inverteu a variável vez_do_computador)
    if not vez_do_computador:
        print("🏆 Fim do jogo! O computador ganhou! Tente de novo!")
        return "Computador"
    else:
        print("🎉 PARABÉNS! Fim do jogo! Você ganhou do computador!")
        return "Usuário"


# Campeonato (melhor de 3)
def campeonato(dificuldade):
    rodada = 1
    placar = {"Computador": 0, "Usuário": 0}
    while rodada <= 3:
        print(f"\n{'='*10} Rodada {rodada} de 3 {'='*10}")
        vencedor = partida(dificuldade)
        placar[vencedor] += 1
        rodada += 1

    print("\n" + "=" * 35)
    print("**** Final do campeonato! ****")
    print(f"Placar: Você {placar['Usuário']} X {placar['Computador']} Computador")
    if placar["Usuário"] > placar["Computador"]:
        print("🏅 Você é o grande campeão!")
    else:
        print("🤖 O computador levou a melhor dessa vez!")
    print("=" * 35)


# Menu Inicial
print("=" * 40)
print("       🪙 BEM-VINDO AO JOGO DO NIM 🪙")
print("=" * 40)
print("Regra: Quem tirar a última peça vence!\n")
time.sleep(1)

print("Escolha o nível de dificuldade:")
print("1 - Fácil (Para aquecer)")
print("2 - Médio (Um desafio justo)")
print("3 - Impossível (Desafio do curso USP)")
dificuldade = ler_inteiro("Digite a dificuldade (1, 2 ou 3): ")
while dificuldade not in [1, 2, 3]:
    dificuldade = ler_inteiro("Opção inválida! Escolha 1, 2 ou 3: ")

print("\nEscolha o modo de jogo:")
print("1 - Partida isolada")
print("2 - Campeonato (3 rodadas)")
start = ler_inteiro("Digite sua escolha (1 ou 2): ")
while start not in [1, 2]:
    start = ler_inteiro("Opção inválida! Escolha 1 ou 2: ")

if start == 1:
    print("\nVocê escolheu uma partida isolada!")
    partida(dificuldade)
else:
    print("\nVocê escolheu um campeonato!")
    campeonato(dificuldade)