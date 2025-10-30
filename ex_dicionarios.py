# Exercício 1: Criando um Dicionário
# Crie um dicionário chamado 'aluno' com as seguintes chaves:
# - 'nome': contendo um nome fictício,
# - 'idade': contendo a idade do aluno,
# - 'curso': contendo o curso que ele está matriculado.
# Após criar o dicionário, exiba seus valores no seguinte formato:
# Nome: <nome>
# Idade: <idade>
# Curso: <curso>

aluno = {
    "nome": "chapolin",
    "idade": 53,
    "curso": "Economia"
}

print("Nome:", aluno["nome"])
print("Idade:", aluno["idade"])
print("Curso:", aluno["curso"])


# Exercício 2: Manipulação de Dicionário
# Dado o dicionário abaixo:
# produto = {
#     "nome": "Teclado Mecânico",
#     "preco": 350.00,
#     "estoque": 10
# }
# 1. Adicione uma nova chave chamada 'marca' com um valor de sua escolha.
# 2. Atualize o preço do produto para R$ 320,00.
# 3. Reduza o estoque em 2 unidades.
# 4. Remova a chave 'marca' do dicionário.
# 5. Exiba o dicionário atualizado.

produto = {
    "nome": "Teclado Mecânico",
    "preco": 350.00,
    "estoque": 10
}

produto["marca"] = "ExemploTech"   # 1
produto["preco"] = 320.00          # 2
produto["estoque"] = produto["estoque"] - 2   # 3
del produto["marca"]               # 4

print("Produto atualizado:", produto)  # 5


# Exercício 3: Iterando sobre um Dicionário
# Dado o dicionário:
# notas = {
#     "Alice": 8.5,
#     "Bruno": 7.0,
#     "Carla": 9.2,
#     "Daniel": 6.8
# }
# 1. Itere sobre o dicionário e exiba os nomes dos alunos e suas respectivas notas.
# 2. Calcule a média das notas e exiba o resultado.

notas = {
    "Alice": 8.5,
    "Bruno": 7.0,
    "Carla": 9.2,
    "Daniel": 6.8
}

for nome, nota in notas.items():         # 1
    print(nome, "-", nota)

soma = 0.0
qtd = 0
for nota in notas.values():              # 2
    soma += nota
    qtd += 1
media = soma / qtd if qtd > 0 else 0.0
print("Média das notas:", media)


# Exercício 4: Soma de Valores
# Dado um dicionário com valores numéricos, percorra o dicionário e some todos os valores.
# Exemplo:
# numeros = {"a": 10, "b": 20, "c": 30}
# Saída esperada: 60

numeros = {"a": 10, "b": 20, "c": 30}

total = 0
for valor in numeros.values():
    total += valor
print("Soma dos valores:", total)


# Exercício 5: Contagem de Itens Repetidos
# Dado uma lista de elementos, conte a frequência de cada elemento utilizando um dicionário.
# Exemplo:
# lista = ["maçã", "banana", "laranja", "maçã", "banana", "maçã"]
# Saída esperada: {'maçã': 3, 'banana': 2, 'laranja': 1}

lista = ["maçã", "banana", "laranja", "maçã", "banana", "maçã"]

frequencias = {}
for elemento in lista:
    if elemento in frequencias:
        frequencias[elemento] += 1
    else:
        frequencias[elemento] = 1
print("Frequências:", frequencias)


# Exercício 6: Filtrando Dicionário
# Dado um dicionário contendo produtos e seus preços, filtre os produtos que custam mais de R$ 50,00.
# Exemplo:
# produtos = {"caneta": 10, "mochila": 80, "caderno": 45, "notebook": 3000}
# Saída esperada: {"mochila": 80, "notebook": 3000}

produtos = {"caneta": 10, "mochila": 80, "caderno": 45, "notebook": 3000}

filtrados = {}
for nome, preco in produtos.items():
    if preco > 50:
        filtrados[nome] = preco

print("Filtrados (> 50):", filtrados)


# Exercício 7: Tradutor Simples
# Crie um dicionário chamado 'tradutor' que contém algumas palavras em inglês como chaves e suas traduções para português como valores.
# Peça ao usuário para digitar uma palavra em inglês e exiba sua tradução, caso exista no dicionário.
# Se a palavra não estiver cadastrada, exiba "Palavra não encontrada".

tradutor = {
    "book": "livro",
    "apple": "maçã",
    "computer": "computador",
    "keyboard": "teclado",
    "mouse": "mouse",
    "house": "casa",
    "water": "água",
}

palavra = input("Digite uma palavra em inglês: ").strip().lower()
if palavra in tradutor:
    print("Tradução:", tradutor[palavra])
else:
    print("Palavra não encontrada")


# Exercício 8: Lista de Compras
# Crie um dicionário onde as chaves são nomes de produtos e os valores são quantidades.
# Permita ao usuário adicionar produtos, atualizar quantidades e remover itens.
# No final, exiba a lista completa de compras.

lista_compras = {}  # produto -> quantidade

while True:
    print("\nMENU (a=adicionar, u=atualizar, r=remover, l=listar, s=sair)")
    op = input("Escolha: ").strip().lower()

    if op == "a":
        prod = input("Produto: ").strip().lower()
        qtd = int(input("Quantidade: "))
        if prod in lista_compras:
            lista_compras[prod] += qtd
        else:
            lista_compras[prod] = qtd
        print("Adicionado/atualizado.")

    elif op == "u":
        prod = input("Produto para atualizar: ").strip().lower()
        if prod in lista_compras:
            qtd = int(input("Nova quantidade: "))
            lista_compras[prod] = qtd
            print("Quantidade atualizada.")
        else:
            print("Produto não encontrado.")

    elif op == "r":
        prod = input("Produto para remover: ").strip().lower()
        if prod in lista_compras:
            del lista_compras[prod]
            print("Removido.")
        else:
            print("Produto não encontrado.")

    elif op == "l":
        print("Lista de compras:", lista_compras)

    elif op == "s":
        break

    else:
        print("Opção inválida.")

print("Lista final:", lista_compras)


# Exercício 9: Dicionário Aninhado
# Crie um dicionário chamado 'turma' onde as chaves são nomes de alunos e os valores são dicionários contendo:
# - "idade" (inteiro),
# - "notas" (lista de três notas).
# Exemplo de estrutura:
# turma = {
#     "Ana": {"idade": 17, "notas": [8, 9, 7]},
#     "Pedro": {"idade": 18, "notas": [6, 7, 8]},
#     "Mariana": {"idade": 17, "notas": [9, 10, 8]}
# }
# 1. Adicione um novo aluno ao dicionário.
# 2. Calcule a média de notas de cada aluno e exiba no formato:
#    Ana: Média 8.0
#    Pedro: Média 7.0
#    Mariana: Média 9.0
# 3. Encontre o aluno com a maior média e exiba o nome dele.

turma = {
    "Ana": {"idade": 17, "notas": [8, 9, 7]},
    "Pedro": {"idade": 18, "notas": [6, 7, 8]},
    "Mariana": {"idade": 17, "notas": [9, 10, 8]}
}

turma["Lucas"] = {"idade": 18, "notas": [7, 8, 9]}  # 1

medias = {}  # nome -> média  # 2
for nome, dados in turma.items():
    notas = dados["notas"]
    soma = 0
    for n in notas:
        soma += n
    media = soma / len(notas) if notas else 0
    medias[nome] = media
    print(f"{nome}: Média {media:.1f}")

aluno_top = None        # 3
maior_media = None
for nome, m in medias.items():
    if (maior_media is None) or (m > maior_media):
        maior_media = m
        aluno_top = nome

print("Maior média:", aluno_top)


# Exercício 10: Cadastro de Funcionários
# Crie um programa que permita cadastrar funcionários em uma empresa.
# O programa deve permitir adicionar funcionários com os seguintes dados:
# - Nome
# - Cargo
# - Salário
# Os funcionários devem ser armazenados em um dicionário onde a chave é o nome e o valor é outro dicionário com os dados do funcionário.
# O programa deve permitir consultar funcionários pelo nome e exibir suas informações.

funcionarios = {}  # nome -> {"cargo": ..., "salario": ...}

while True:
    print("\nMENU (c=cadastrar, q=consultar, t=todos, s=sair)")
    op = input("Escolha: ").strip().lower()

    if op == "c":
        nome = input("Nome: ").strip()
        cargo = input("Cargo: ").strip()
        salario = float(input("Salário: "))
        funcionarios[nome] = {"cargo": cargo, "salario": salario}
        print("Cadastrado.")

    elif op == "q":
        nome = input("Consultar nome: ").strip()
        if nome in funcionarios:
            dados = funcionarios[nome]
            print(f"Nome: {nome} | Cargo: {dados['cargo']} | Salário: R$ {dados['salario']:.2f}")
        else:
            print("Funcionário não encontrado.")

    elif op == "t":
        print("Funcionários cadastrados:")
        for nome, dados in funcionarios.items():
            print(f"- {nome}: Cargo={dados['cargo']}, Salário=R$ {dados['salario']:.2f}")

    elif op == "s":
        break

    else:
        print("Opção inválida.")
