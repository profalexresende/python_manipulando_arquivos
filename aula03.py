#AULA 03 ----------------------------
def cadastrarJogador():
    nome = input("Digite seu nome: ")
    pontuacao = input("Digite sua pontuação: ")

    arquivo = open("jogadores.txt", "a")#MODO EDIÇÃO
    arquivo.write(nome + " - " + pontuacao + "\n")
    arquivo.close()

    print("Jogador salvo!")

def verRanking():
    arquivo = open("jogadores.txt", "r")#MODO SOMENTE LEITURA
    linhas = arquivo.readlines()
    arquivo.close()

    print("=== RANKING ===")

    for linha in linhas:
        print(linha)

while True:
    print("1 - Cadastrar jogador")
    print("2 - Ver ranking")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrarJogador()
    elif opcao == "2":
        verRanking()
    elif opcao == "3":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida!")




