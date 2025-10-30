# ex_variaveis.py

# 1.  Identificação de Tipos:
# Crie variáveis que representem:
# -   sua idade
# -   sua altura
# -   seu nome
# -   se você é estudante
# Depois, use a função type() para mostrar o tipo de cada variável.

idade = 23
altura = 1.65
nome = Thatiely
estudante = True

print(type(idade))
print(type(altura))
print(type(nome))
print(type(estudante))

# 2.  Conversão de Tipos:
# O usuário digita a sua idade.
# -   Converta essa entrada para número inteiro.
# -   Some +5 anos e mostre o resultado.

idade = int(input("Digite a sua idade: "))
idade = idade + 5
print(idade)

# 3.  Soma de Números Inteiros:
# Leia dois números inteiros e exiba a soma deles. 
# Entrada: Dois números inteiros. 
# Saída: A soma dos dois números. 
# Exemplo: Entrada: 3, 5 Saída: 8

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
soma = num1 + num2
print(f"A soma é {soma}")


# 4.  Média de Três Números Inteiros Enunciado:
# Escreva um programa que leia três números inteiros e determine a média deles. 
# Entrada: Três números inteiros.
# Saída: Média dos três números. 
# Exemplo: 
# Entrada: 5, 1, 12 
# Saída: 6
# 

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))
media = (n1 + n2 + n3) / 3
print(f"A média é {media}")



# 5.  Média Ponderada (Padrão Ibmec):
# Escreva um programa que receba as 3 notas das avaliações dos alunos e determine a média final através da ponderação padrão do Ibmec. 
# Entrada: Três números (notas). 
# Saída: Nota Final. 
# Exemplo: 
# Entrada: 5, 6.5, 10 
# # Saída: 6
ap1 = float(input("Digite a nota da AP1: "))
ap2 = float(input("Digite a nota da AP2: "))
ac  = float(input("Digite a nota da AC: "))
media_final = 0.4 * ap1 + 0.4 * ap2 + 0.2 * ac
print(f"Sua média final é {media_final}")


# 6.  Manipulação de Strings:
# Peça o nome completo do usuário.
# -   Mostre o nome em letras maiúsculas.
# -   Mostre apenas o primeiro nome.
# -   Mostre a quantidade de letras do nome (sem contar os espaços).
nome = input("Digite o nome completo: ")
print(nome.upper())
primeiro = nome.split()[0]
print(primeiro)
quantidade_de_letras = len(nome.replace(" ", ""))
print(quantidade_de_letras)
