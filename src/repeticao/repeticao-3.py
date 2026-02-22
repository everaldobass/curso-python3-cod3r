pergunta = "Deseja continuar? (S/N)"
resposta = input(pergunta)
quantidade = 1


while resposta.lower() != "n":
    print(f"Continuando, pela quantidade: {quantidade} vezes")
    resposta = input(pergunta)

    quantidade = quantidade + 1

print("Fim do exemplo: ")