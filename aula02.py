#AULA 02 ----------------------------
print("1 - Cadastrar jogador")
print("2 - Ver ranking")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    nome = input("Digite seu nome: ")
    pontuacao = input("Digite sua pontuação: ")

    arquivo = open("jogadores.txt", "a")#MODO EDIÇÃO
    arquivo.write(nome + " - " + pontuacao + "\n")
    arquivo.close()

    print("Jogador salvo!")

elif opcao == "2":
    arquivo = open("jogadores.txt", "r")#MODO SOMENTE LEITURA
    linhas = arquivo.readlines()
    arquivo.close()

    print("=== RANKING ===")

    for linha in linhas:
        print(linha)

else:
    print("Opção inválida!")



