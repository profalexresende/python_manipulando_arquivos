
nome = input("Nome: ")
idade = input("Idade: ")
pontuacao = input("Pontuação: ")

arquivo = open("jogadores.csv", "a")
arquivo.write(f"{nome},{idade},{pontuacao}\n")

arquivo.close()

arquivo = open("jogadores.csv", "r")
linhas = arquivo.readlines()
arquivo.close()

print("=== JOGADORES ===")

for linha in linhas:
    dados = linha.strip().split(",")

    nome = dados[0]
    idade = dados[1]
    pontuacao = dados[2]

    print(nome, "-", idade, "-", pontuacao)
