# Lista
lista = [1, 2, 3, 4, 5]

# Imprime o valor na tela
print(f"Valor de uma: {lista[0]}")
print(f"Valor de uma: {lista[1]}")
print(f"Valor de uma: {lista[2]}")
print(f"Valor de uma: {lista[3]}")
print(f"Valor de uma: {lista[4]}")

# Adicionando o valor 20 no indece 1
lista[1] = 20
print(f"Valor de uma: {lista}")

# Append
lista.append(100)
print(lista)

# Remove
lista.remove(3)
print(lista)

#Ordenar valor
lista.sort()
print(lista)

# Tamanho da lista
print(len(lista))

# Verificar valores em uma lista
print(2 in lista)
print(10 in lista)
