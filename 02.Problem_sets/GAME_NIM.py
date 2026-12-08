# Exercicio programa completo - curso de Python do IME-USP
# Blibiotecas:
import time

# Definindo as funções do jogo do NIM
# Como o computador jogará
  
def computador_escolhe_jogada(n, m):
    jogada = 1 
    while jogada <= m:
        if (n - jogada) % (m + 1) == 0:
            return jogada            
        else:
            jogada += 1
    if n <= m:
        return n
    else:
        return m


# Salvando a jogada do usuário
def usuario_escolhe_jogada(n, m):
    jogada = int(input("Quantas peças você vai tirar? "))
    while jogada < 1 or jogada > m or jogada > n:
        print("Oops! Jogada inválida! Tente de novo.")
        jogada = int(input("Quantas peças você vai tirar? "))
    return jogada


# Definindo como será a partida      
def partida():
    n = int(input("Quantas peças? "))
    m = int(input("Limite de peças por jogada? "))    
    if n % (m + 1) == 0:
        print("Você começa!")
        vez_do_computador = False
    else:        
        print("Computador começa!")
        vez_do_computador = True
    while n > 0:
        print("Computador pensando...")
        time.sleep(1.5)
        if vez_do_computador:
            jogada = computador_escolhe_jogada(n, m)
            n = n - jogada 
            if jogada == 1:
                print("O computador tirou uma peça.") 
                    
            else:
                print(f"O computador tirou {jogada} peças.")
            vez_do_computador = False
        else:
            jogada = usuario_escolhe_jogada(n, m)
            n = n - jogada
            if jogada == 1:
                print("Você tirou uma peça.")
            else:
                print(f"Você tirou {jogada} peças.")
            vez_do_computador = True
        if n == 1:
            print("Agora resta apenas uma peça no tabuleiro.")
        else:
            print(f"Agora restam {n} peças no tabuleiro.")
    if n == 0:        
        if vez_do_computador == False:
            print("Fim do jogo! O computador ganhou!")
            return "Computador"
        else:
            print("Fim do jogo! Você ganhou!")
            return "Usuário"  
    
   
# Definindo como será o campeonato
def campeonato():
    rodada = 1
    placar = {"Computador": 0, "Usuário": 0}
    while rodada <= 3:
        print(f"**** Rodada {rodada} ****")       
        vencedor = partida()
        placar[vencedor] += 1
        rodada += 1
    
    print("**** Final do campeonato! ****")
    print(f"Placar: Você {placar['Usuário']} X {placar['Computador']} Computador")
   
# Esperienciação do jogo
def mostrar_tabuleiro(n):
    print("\n" + " 🪙 " * n)  # ou " | " * n se o terminal não exibir emojis
    print(f"Peças na mesa: {n}\n")
    
    
# Interação com o usuário
print("Bem-vindo ao jogo do NIM! Escolha:")
time.sleep(1.5)
print("1 - para jogar uma partida isolada")
time.sleep(1.5)
start = int(input("2 - para jogar um campeonato "))

 #Partida isolada ou campeonato
if start == 1:
        print("Você escolheu uma partida isolada!")
        partida()
else:
        print("Você escolheu um campeonato!")    
        campeonato()


    