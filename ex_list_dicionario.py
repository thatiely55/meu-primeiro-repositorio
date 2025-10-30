# Exercício 1 – Faturamento diário
# Você tem um registro de vendas de uma loja durante a semana:
# faturamento = [
#  {"dia": "segunda", "valor": 1200},
#  {"dia": "terça", "valor": 1500},
#  {"dia": "quarta", "valor": 900},
#  {"dia": "quinta", "valor": 1800},
#  {"dia": "sexta", "valor": 2400},
# ]
# 1. Calcule o faturamento total da semana.
# 2. Descubra qual foi o dia de maior faturamento.
# 3. Calcule a média de vendas.

faturamento = [
    {"dia": "segunda", "valor": 1200},
    {"dia": "terça", "valor": 1500},
    {"dia": "quarta", "valor": 900},
    {"dia": "quinta", "valor": 1800},
    {"dia": "sexta", "valor": 2400},
]

fat_total = 0
for item in faturamento:
    fat_total += item["valor"]

dia_maior = None
valor_maior = None
for item in faturamento:
    if (valor_maior is None) or (item["valor"] > valor_maior):
        valor_maior = item["valor"]
        dia_maior = item["dia"]

media_fat = fat_total / len(faturamento) if faturamento else 0

print("Total:", fat_total)
print("Dia de maior faturamento:", dia_maior)
print("Média:", media_fat)


# Exercício 2 – Estoque de produtos
# Uma empresa tem o seguinte estoque:
# estoque = { # estoques em 3 filiais
#  "notebook": [5, 7, 3],  
#  "mouse": [20, 25, 18],
#  "teclado": [12, 14, 9],
# }
# 1. Calcule o estoque total de cada produto.
# 2. Descubra qual produto tem o menor estoque total.
# 3. Transforme os totais em um novo dicionário.

estoque = {
    "notebook": [5, 7, 3],
    "mouse": [20, 25, 18],
    "teclado": [12, 14, 9],
}

totais = {}
for produto, listas in estoque.items():
    soma = 0
    for qtd in listas:
        soma += qtd
    totais[produto] = soma

produto_menor = None
menor_total = None
for produto, total in totais.items():
    if (menor_total is None) or (total < menor_total):
        menor_total = total
        produto_menor = produto

novos_totais = dict(totais)

print("Totais por produto:", totais)
print("Menor estoque total:", produto_menor, "-", menor_total)
print("Dicionário de totais:", novos_totais)


# Exercício 3 – Funcionários e salários
# Considere a lista de funcionários:
# funcionarios = [
#  {"nome": "Ana", "salario": 4500, "departamento": "RH"},
#  {"nome": "Carlos", "salario": 7000, "departamento": "TI"},
#  {"nome": "Beatriz", "salario": 5200, "departamento": "Financeiro"},
#  {"nome": "João", "salario": 4800, "departamento": "TI"},
# ]
# 1. Calcule a folha salarial total da empresa.
# 2. Descubra qual funcionário ganha mais.
# 3. Agrupe os salários por departamento em um dicionário.

funcionarios = [
    {"nome": "Ana", "salario": 4500, "departamento": "RH"},
    {"nome": "Carlos", "salario": 7000, "departamento": "TI"},
    {"nome": "Beatriz", "salario": 5200, "departamento": "Financeiro"},
    {"nome": "João", "salario": 4800, "departamento": "TI"},
]

folha_total = 0
for f in funcionarios:
    folha_total += f["salario"]

maior_salario = None
nome_maior = None
for f in funcionarios:
    if (maior_salario is None) or (f["salario"] > maior_salario):
        maior_salario = f["salario"]
        nome_maior = f["nome"]

salarios_por_dep = {}
for f in funcionarios:
    dep = f["departamento"]
    if dep not in salarios_por_dep:
        salarios_por_dep[dep] = []
    salarios_por_dep[dep].append(f["salario"])

print("Folha total:", folha_total)
print("Maior salário:", nome_maior, "-", maior_salario)
print("Salários por departamento:", salarios_por_dep)


# Exercício 4 – Pesquisa de satisfação
# Uma pesquisa coletou avaliações de clientes (0 a 10):
# avaliacoes = {
#  "loja A": [8, 9, 7, 10, 6],
#  "loja B": [5, 7, 6, 8, 7],
#  "loja C": [9, 8, 9, 10, 9],
# }
# 1. Calcule a média de satisfação de cada loja.
# 2. Descubra qual loja tem a maior média.
# 3. Gere um dicionário só com as médias.

avaliacoes = {
    "loja A": [8, 9, 7, 10, 6],
    "loja B": [5, 7, 6, 8, 7],
    "loja C": [9, 8, 9, 10, 9],
}

medias = {}
for loja, notas in avaliacoes.items():
    soma = 0
    for n in notas:
        soma += n
    medias[loja] = soma / len(notas) if notas else 0

loja_top = None
maior_media = None
for loja, m in medias.items():
    if (maior_media is None) or (m > maior_media):
        maior_media = m
        loja_top = loja

medias_por_loja = dict(medias)

print("Médias por loja:", medias_por_loja)
print("Maior média:", loja_top, "-", maior_media)


# Exercício 5 – Controle de vendas
# Os vendedores registraram suas vendas do mês:
# vendas = [
#  {"vendedor": "Marcos", "itens": {"notebook": 2, "mouse": 5}},
#  {"vendedor": "Lucia", "itens": {"notebook": 1, "teclado": 3}},
#  {"vendedor": "Paula", "itens": {"mouse": 4, "teclado": 2}},
# ]
# 1. Calcule quantos notebooks foram vendidos no total.
# 2. Descubra qual vendedor vendeu mais itens no mês.
# 3. Monte um dicionário consolidando o total de cada produto.

vendas = [
    {"vendedor": "Marcos", "itens": {"notebook": 2, "mouse": 5}},
    {"vendedor": "Lucia", "itens": {"notebook": 1, "teclado": 3}},
    {"vendedor": "Paula", "itens": {"mouse": 4, "teclado": 2}},
]

total_notebooks = 0
for v in vendas:
    if "notebook" in v["itens"]:
        total_notebooks += v["itens"]["notebook"]

mais_vendeu_nome = None
mais_vendeu_qtd = None
for v in vendas:
    qtd_total = 0
    for qtd in v["itens"].values():
        qtd_total += qtd
    if (mais_vendeu_qtd is None) or (qtd_total > mais_vendeu_qtd):
        mais_vendeu_qtd = qtd_total
        mais_vendeu_nome = v["vendedor"]

consolidado = {}
for v in vendas:
    for produto, qtd in v["itens"].items():
        if produto not in consolidado:
            consolidado[produto] = 0
        consolidado[produto] += qtd

print("Notebooks vendidos:", total_notebooks)
print("Quem mais vendeu (qtd):", mais_vendeu_nome, "-", mais_vendeu_qtd)
print("Consolidado por produto:", consolidado)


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

# 1) adicionar novo aluno
turma["Lucas"] = {"idade": 18, "notas": [7, 8, 9]}

# 2) médias por aluno
medias = {}  # nome -> média
for nome, dados in turma.items():
    notas = dados["notas"]
    soma = 0
    for n in notas:
        soma += n
    media = soma / len(notas) if notas else 0
    medias[nome] = media
    print(f"{nome}: Média {media:.1f}")

# 3) aluno com maior média (sem lambda/key)
aluno_top = None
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
