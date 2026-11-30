import pandas as pd

idades_lista = [25, 30, 22, 28]

idades_series = pd.Series([25, 30, 22, 28])

print(f"Lista: \n{idades_lista}\n")
print(f"Series: \n{idades_series}")

# DataFrames: Lendo Planilhas do Excel 
df = pd.read_excel('base_invest.xlsx')  # Lê a planilha Excel da Pasta 

print(df.head())                       # Exibe as 5 primeiras linhas 
# Abrir abas de planilhas do excel diferentes 

df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes') 

df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo') 

print(df_transacoes.head()) 
print(df_ativo.head()) 

# Perguntas da análise
# Quais são as máximas e mínimas de operação de compra e venda das transações:
# Qual CNPJ tem o ativo de maior valor?
# Qual o valor total de transações de cada participante?

# 1. Filtrar o DataFrame pela coluna 'operação'

# Pergunta 1 (Máximo e Mínimo)

df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

# 2. Encontrar o preço máximo e mínimo em cada operação:
max_compra_preco = df_compra['preco'].max()
min_compra_preco = df_compra['preco'].min()
max_venda_preco = df_venda['preco'].max()
min_venda_preco = df_venda['preco'].min()
