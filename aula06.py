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


while True:
    print("\n1 - Cadastrar jogador")
    print("2 - Ver jogadores")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_jogador()

    elif opcao == "2":
        ver_jogadores()

    elif opcao == "3":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
