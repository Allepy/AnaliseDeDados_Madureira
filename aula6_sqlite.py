import sqlite3
import pandas as pd

conexao = sqlite3.connect('vendas_online.db')


# Abre o arquivo CSV
df = pd.read_csv('vendas_produtos.csv')

# Pega o arquivo CSV e armazena na tabela 'produtos' no bd:
df.to_sql('produtos', conexao, if_exists='replace', index=False)

