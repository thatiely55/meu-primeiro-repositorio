import matplotlib.pyplot as plt
import pandas as pd

file = 'empresas_desempenho.csv'
df=pd.read_csv(file)
df.head()
# Gráfico de linha
filtro = df['Setor']=='Comércio'
df_com = df.loc[filtro]
plt.figure(figsize=(8,5))
plt.plot(df_com['Ano'], df_com['Receita'])
plt.title('Grafico de linha Receita x Ano')
plt.xlabel('Ano')
plt.ylabel('Ano')
plt.show()
# Grafico de barras
df_grouped = df.groupby('Setor')['Receita'].sum().reset_index()
plt.figure(figsize=(8,5))
plt.bar(df_grouped['Setor'], df_grouped['Receita'])
plt.title('Grafico de barras Setor x Receita')
plt.xlabel('Setor')
plt.ylabel('Receita')
plt.show
# Grafico de Pizza
df_part = df.groupby('Setor')['ParticipacaoMercado'].mean().reset_index()
plt.figure(figsize=(8,5))
plt.pie(df_part['ParticipacaoMercado'], autopct='%1.2F%%')
plt.title('Grafico de Pizza de Participacao do Mercado')
plt.show()




import matplotlib.pyplot as plt
import pandas as pd

# === Carregar dados ===
file = 'empresas_desempenho.csv'
df = pd.read_csv(file)

# === Paleta moderna e harmônica (dashboard premium) ===
cores = ['#007AFF', '#34C759', '#FF9500', '#AF52DE', '#FF2D55', '#5AC8FA']

# === Configurações globais de estilo ===
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Lato', 'Segoe UI', 'DejaVu Sans'],
    'axes.edgecolor': '#CCCCCC',
    'axes.linewidth': 1.5,
    'axes.labelcolor': '#333333',
    'axes.titlesize': 16,
    'axes.titleweight': 'bold',
    'xtick.color': '#444444',
    'ytick.color': '#444444',
    'figure.facecolor': 'white'
})

# ======= GRÁFICO DE LINHA =======
filtro = df['Setor'] == 'Comércio'
df_com = df.loc[filtro]

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(
    df_com['Ano'],
    df_com['Receita'],
    color='#007AFF',
    marker='o',
    markersize=9,
    linewidth=3,
    markerfacecolor='#FF9500',
    markeredgecolor='white'
)

# Números visíveis sobre os pontos
for x, y in zip(df_com['Ano'], df_com['Receita']):
    ax.text(x, y + (y*0.02), f'{y:,.0f}', ha='center', fontsize=11, color='#222222', fontweight='bold')

# Estilo do gráfico
ax.set_title('Evolução da Receita – Setor de Comércio', pad=15)
ax.set_xlabel('Ano', fontsize=12)
ax.set_ylabel('Receita (R$)', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.3)
ax.set_facecolor('#F9F9FB')
ax.spines['top'].set_visible(True)
ax.spines['right'].set_visible(True)
ax.spines['top'].set_color('#AAAAAA')
ax.spines['right'].set_color('#AAAAAA')
plt.tight_layout()
plt.show()


# ======= GRÁFICO DE BARRAS =======
df_grouped = df.groupby('Setor')['Receita'].sum().reset_index()

fig, ax = plt.subplots(figsize=(10, 6))
barras = ax.bar(df_grouped['Setor'], df_grouped['Receita'], color=cores, edgecolor='#222222', linewidth=1.2)

ax.set_title('Receita Total por Setor', pad=15)
ax.set_xlabel('Setor', fontsize=12)
ax.set_ylabel('Receita (R$)', fontsize=12)

# Números sobre as barras
for barra in barras:
    altura = barra.get_height()
    ax.text(
        barra.get_x() + barra.get_width()/2,
        altura + (altura*0.02),
        f'{altura:,.0f}',
        ha='center',
        va='bottom',
        fontsize=11,
        color='#111111',
        fontweight='bold'
    )

ax.grid(axis='y', linestyle='--', alpha=0.3)
ax.set_facecolor('#F9F9FB')
for spine in ax.spines.values():
    spine.set_color('#AAAAAA')
plt.tight_layout()
plt.show()


# ======= GRÁFICO DE PIZZA =======
df_part = df.groupby('Setor')['ParticipacaoMercado'].mean().reset_index()

fig, ax = plt.subplots(figsize=(8, 8))
wedges, texts, autotexts = ax.pie(
    df_part['ParticipacaoMercado'],
    labels=df_part['Setor'],
    autopct='%1.1f%%',
    colors=cores,
    startangle=90,
    wedgeprops={'edgecolor': 'white', 'linewidth': 1.5},
    textprops={'fontsize': 11, 'color': '#222222'}
)

plt.setp(autotexts, size=12, weight='bold', color='black')
ax.set_title('Participação Média de Mercado por Setor', pad=20)
ax.set_facecolor('#F9F9FB')

# Borda ao redor da figura
fig.patch.set_edgecolor('#AAAAAA')
fig.patch.set_linewidth(2)

plt.tight_layout()
plt.show()
