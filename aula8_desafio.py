
import sqlite3
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Conecta o banco de dados
conexao = sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close() 

# 2. Converte a coluna 'preco' para Array Numpy
valor_total_array = df_pedidos['valor_total'].to_numpy()
print(type(valor_total_array), '-> Total:', len(valor_total_array))

media   = np.mean(valor_total_array)
mediana = np.median(valor_total_array)
distancia = (media - mediana) / mediana

print(f'Média:     R$ {media:.2f}')
print(f'Mediana:   R$ {mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}%')

# Resultado real na nossa loja (200 produtos):

# Média: R$ 342,85  |  Mediana: R$ 120,00  |  Distância: 185,71% !​

if abs(distancia) <= 0.10:    # Até 10%​
    print('A média é confiável!')
elif abs(distancia) < 0.25:   # Entre 10% e 25%​
    print('Influência moderada de valores extremos.')
else:                         # 25% ou mais​
    print('Média NÃO confiável! Use a mediana como referência.')

# No nosso caso (185,71%): metade dos produtos custa até R$ 120,00, mas alguns itens caros (até R$ 4.500) puxaram a média para R$ 342,85!​

# Plotagem do gráfico: Histograma
plt.hist(valor_total_array, bins=20, color='#008080', edgecolor= 'white')
#Teste mudar o valor de bins para 10 ou 30 para ver a diferença
plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço(R$)')
plt.ylabel('Valor Total de Pedidos')
plt.show()