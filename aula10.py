import json


def carregar_dados():
    try:
        with open("jogadores.json", "r",encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except:
        return []


def salvar_dados(jogadores):
    with open("jogadores.json", "w",encoding="utf-8") as arquivo:
        #ensure_ascii=False para não tranformar caracteres especiais em código
        json.dump(jogadores, arquivo, indent=4,ensure_ascii=False)

def cadastrar_jogador():
    jogadores = carregar_dados()

    nome = input("Nome: ")
    idade = int(input("Idade: "))
    pontuacao = int(input("Pontuação: "))

    jogador = {
        "nome": nome,
        "idade": idade,
        "pontuacao": pontuacao
    }

    jogadores.append(jogador)

    salvar_dados(jogadores)

    print("Jogador cadastrado com sucesso!")


def ver_jogadores():
    jogadores = carregar_dados()

    print("\n=== JOGADORES ===")

    if len(jogadores) == 0:
        print("Nenhum jogador cadastrado.")
        return

    for jogador in jogadores:
        print(f"{jogador['nome']} - {jogador['pontuacao']}")


while True:
    print("\n=== SISTEMA DE JOGADORES ===")
    print("1 - Cadastrar jogador")
    print("2 - Ver jogadores")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_jogador()

    elif opcao == "2":
        ver_jogadores()

    elif opcao == "3":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida!")