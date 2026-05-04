import random
import os

def inicializar_matriz(tamanho, valor):
    return [[valor for _ in range(tamanho)] for _ in range(tamanho)]

def colocar_bombas(matriz, quantidade):
    tamanho = len(matriz)
    bombas_colocadas = 0
    while bombas_colocadas < quantidade:
        l, c = random.randint(0, tamanho-1), random.randint(0, tamanho-1)
        if matriz[l][c] != "B":
            matriz[l][c] = "B"
            bombas_colocadas += 1

def mostrar_tabuleiro(matriz_visivel):
    tamanho = len(matriz_visivel)
    print("\n   " + " ".join(str(i) for i in range(tamanho)))
    for i in range(tamanho):
        print(f"{i} |" + "|".join(matriz_visivel[i]) + "|")

def salvar_ranking(nome, pontos):
    with open("ranking.txt", "a") as f:
        f.write(f"{nome},{pontos}\n")

def exibir_ranking():
    print("\n=== RANKING DE JOGADORES ===")
    if not os.path.exists("ranking.txt"):
        print("Nenhum dado encontrado.")
        return
    with open("ranking.txt", "r") as f:
        dados = [linha.strip().split(",") for linha in f.readlines()]
        ranking = sorted(dados, key=lambda x: int(x[1]), reverse=True)
        for i, (nome, pontos) in enumerate(ranking, 1):
            print(f"{i}. {nome} - {pontos} pontos")

def jogar():
    print("--- Bem-vindo ao Campo Minado ---")
    nome = input("Digite seu nome: ")

    tamanho = 5
    minas = 3
    pontos = 0

    tabuleiro_real = inicializar_matriz(tamanho, "0")
    tabuleiro_visivel = inicializar_matriz(tamanho, "?")
    colocar_bombas(tabuleiro_real, minas)

    while True:
        mostrar_tabuleiro(tabuleiro_visivel)
        try:
            l = int(input("Escolha a Linha: "))
            c = int(input("Escolha a Coluna: "))

            if tabuleiro_real[l][c] == "B":
                print(f"\nBOOM! Você atingiu uma bomba. Fim de jogo, {nome}!")
                break
            else:
                if tabuleiro_visivel[l][c] == "?":
                    tabuleiro_visivel[l][c] = "V"
                    pontos += 10
                    print(f"Lugar seguro! Pontos: {pontos}")

                vazios = sum(row.count("?") for row in tabuleiro_visivel)
                if vazios == 0:
                    print(f"\nParabéns {nome}, você limpou o campo!")
                    break
        except (ValueError, IndexError):
            print("Entrada inválida! Escolha números entre 0 e 4.")

    salvar_ranking(nome, pontos)
    print(f"\nPontuação final de {pontos} salva com sucesso!")

    opcao = input("\nDeseja ver o ranking? (s/n): ")
    if opcao.lower() == 's':
        exibir_ranking()

if __name__ == "__main__":
    jogar()
