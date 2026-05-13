import json

jogador = {
    "nome": "Alex",
    "idade": 16,
    "pontuacao": 1500
}

jogadores = []

jogadores.append(jogador)

with open("jogadores.json", "w") as arquivo:
    json.dump(jogadores, arquivo, indent=4)

with open("jogadores.json", "r") as arquivo:
    dados = json.load(arquivo)

for jogador in dados:
    print(f"Nome: {jogador['nome']}")
    print(f"Pontuação: {jogador['pontuacao']}")