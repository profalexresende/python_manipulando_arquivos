import csv

def cadastrar_jogador():
    nome = input("Nome: ")
    idade = input("Idade: ")
    pontuacao = input("Pontuação: ")

    with open("jogadores.csv", "a", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([nome, idade, pontuacao])

    print("Jogador salvo!")


def ver_jogadores():
    with open("jogadores.csv", "r") as arquivo:
        leitor = csv.reader(arquivo)

        print("=== JOGADORES ===")

        for linha in leitor:
            nome = linha[0]
            idade = linha[1]
            pontuacao = linha[2]

            print(f"{nome} - {idade} - {pontuacao}")

#ACRESENTAR ESTA FUNÇÃO NA AULA 07
def ver_ranking():
    with open("jogadores.csv", "r") as arquivo:
        leitor = csv.reader(arquivo)

        jogadores = []

        for linha in leitor:
            nome = linha[0]
            idade = linha[1]
            pontuacao = int(linha[2])

            jogadores.append([nome, idade, pontuacao])

    jogadores.sort(key=lambda x: x[2], reverse=True)

    print("=== RANKING ===")

    posicao = 1

    for jogador in jogadores:
        print(f"{posicao} - {jogador[0]} - {jogador[2]}")
        posicao += 1


while True:
    print("\n1 - Cadastrar jogador")
    print("2 - Ver jogadores")
    print("3 - Ver ranking") #aula07 - corrigir o menu
    print("4 - Sair")#aula07 - corrigir o menu

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_jogador()

    elif opcao == "2":
        ver_jogadores()
    
    elif opcao == "3":
        ver_ranking()

    elif opcao == "4":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
