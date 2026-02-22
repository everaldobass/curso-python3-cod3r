# Capturar dados de um usuário
ano_nascimento = int(input("Ano de nascimento?: "))

# Imprime na tela
if ano_nascimento >= 1940 and ano_nascimento <=1965:
    geracao = "Baby Booner "
elif ano_nascimento >= 1966 and ano_nascimento <=1980:
    geracao = "Geração X"
elif ano_nascimento >= 1981 and ano_nascimento <=1999:
    geracao = "Geração Milenio"
elif ano_nascimento >= 2000:
    geracao = "geração Alpha"
else:
    geracao = "Não encontrado"
print(geracao)