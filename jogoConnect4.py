import os
import time


linhas = 6
colunas = 7

# matriz principal
tabuleiro = [] 


def preenche_tabuleiro():
    # cria matriz 6x7 
    for i in range(linhas):
        tabuleiro.append([])
        for j in range(colunas):
            tabuleiro[i].append("⚪")  # posição vazia



def mostra_tabuleiro():
    os.system("cls")  # limpa tela

    print("   1   2   3   4   5   6   7")
    for i in range(linhas):
        print(i+1, end=" ")
        for j in range(colunas):
            print(f" {tabuleiro[i][j]} ", end="")
        print("\n")


def insere_peca(coluna, simbolo):
    coluna -= 1  # ajusta índice (usuário começa em 1)

    # percorre de baixo para cima (gravidade)
    #        range(start, end, step)   
    for i in range(linhas-1, -1, -1):
        if tabuleiro[i][coluna] == "⚪":
            tabuleiro[i][coluna] = simbolo
            return i, coluna  # retorna onde caiu

    return None, None  # coluna cheia


def faz_jogada(jogador, simbolo):
    while True:
        mostra_tabuleiro()
        try:
            coluna = int(input(f"{jogador}, escolha a coluna (1-7): "))
        except:
            print("Entrada inválida, aguarde...")
            time.sleep(2)
            continue

        if coluna < 1 or coluna > 7:
            print("Coluna inválida, aguarde...")
            time.sleep(2)
            continue

        linha, col = insere_peca(coluna, simbolo)

        if linha is None:
            print("Coluna cheia! Aguarde e escolha outra...")
            time.sleep(2)
        else:
            return linha, col



def verifica_vitoria(simbolo):

    # horizontal
    for i in range(linhas):
        for j in range(colunas - 3):
            if (tabuleiro[i][j] == simbolo and
                tabuleiro[i][j+1] == simbolo and
                tabuleiro[i][j+2] == simbolo and
                tabuleiro[i][j+3] == simbolo):
                return True

    # vertical
    for j in range(colunas):
        for i in range(linhas - 3):
            if (tabuleiro[i][j] == simbolo and
                tabuleiro[i+1][j] == simbolo and
                tabuleiro[i+2][j] == simbolo and
                tabuleiro[i+3][j] == simbolo):
                return True

    # diagonal \
    for i in range(linhas - 3):
        for j in range(colunas - 3):
            if (tabuleiro[i][j] == simbolo and
                tabuleiro[i+1][j+1] == simbolo and
                tabuleiro[i+2][j+2] == simbolo and
                tabuleiro[i+3][j+3] == simbolo):
                return True

    # diagonal /
    for i in range(3, linhas):
        for j in range(colunas - 3):
            if (tabuleiro[i][j] == simbolo and
                tabuleiro[i-1][j+1] == simbolo and
                tabuleiro[i-2][j+2] == simbolo and
                tabuleiro[i-3][j+3] == simbolo):
                return True

    return False



def verifica_empate():
    for i in range(linhas):
        for j in range(colunas):
            if tabuleiro[i][j] == "⚪":
                return False
    return True


# programa principal

print("="*40)
print("CONNECT 4")
print("="*40)

jogador1 = input("Nome do Jogador 1 (🔴): ")
jogador2 = input("Nome do Jogador 2 (🔵): ")

pontos1 = 0
pontos2 = 0

preenche_tabuleiro()

tempo_inicio = time.time()

while True:

    # jogador 1
    faz_jogada(jogador1, "🔴")
    if verifica_vitoria("🔴"):
        mostra_tabuleiro()
        print(f"{jogador1} venceu!")
        pontos1 = 10
        pontos2 = 0
        break

    if verifica_empate():
        mostra_tabuleiro()
        print("Empate!")
        pontos1 = 3
        pontos2 = 3
        break

    # jogador 2
    faz_jogada(jogador2, "🔵")
    if verifica_vitoria("🔵"):
        mostra_tabuleiro()
        print(f"{jogador2} venceu!")
        pontos2 = 10
        pontos1 = 0
        break

    if verifica_empate():
        mostra_tabuleiro()
        print("Empate!")
        pontos1 = 3
        pontos2 = 3
        break


tempo_fim = time.time()
duracao = int(tempo_fim - tempo_inicio)

# salva ranking
with open("ranking_connect4.txt", "a+") as arq:
    arq.write(f"{jogador1};{pontos1};{duracao}\n")
    arq.write(f"{jogador2};{pontos2};{duracao}\n")


# mostra ranking
dados = []
if os.path.isfile("ranking_connect4.txt"):
    with open("ranking_connect4.txt", "r") as arq:
        dados = arq.readlines()

ranking = sorted(dados, key=lambda x: (int(x.split(";")[1]), int(x.split(";")[2])*-1), reverse=True)

print("\n===== RANKING =====")

pos = 0
for linha in ranking:
    partes = linha.split(";")
    pos += 1
    print(f"{pos}º {partes[0]:15s} {partes[1]} pts {partes[2].strip()} seg")