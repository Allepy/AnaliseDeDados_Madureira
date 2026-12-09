import sqlite3
import csv
import os

# ==============================================================================
# AULA 07 - MODELAGEM DE DADOS, CHAVES (PK/FK) E JUNÇÕES (JOIN) COM SQLITE
# ==============================================================================
# Script de referência (Python padrão, zero dependências externas para testar
# no laboratório). Nos slides da aula, as alunas também podem usar Pandas
# (pd.read_csv + df.to_sql + pd.merge) dentro do venv da turma.

PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PASTA_ATUAL, "vendas_online.db")

# 1. Conectar (ou criar) o banco de dados SQLite local
conexao = sqlite3.connect(DB_PATH)
cursor = conexao.cursor()

# Ativa a verificação de Chave Estrangeira (FK) no SQLite
cursor.execute("PRAGMA foreign_keys = ON;")

# 2. Criar tabelas com Chave Primária (PK) e Chave Estrangeira (FK)
cursor.execute("DROP TABLE IF EXISTS pedidos;")
cursor.execute("DROP TABLE IF EXISTS clientes;")
cursor.execute("DROP TABLE IF EXISTS produtos;")

cursor.execute("""
CREATE TABLE clientes (
    id_cliente INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT
);
""")

cursor.execute("""
CREATE TABLE produtos (
    id_produto INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    categoria TEXT,
    preco REAL,
    estoque INTEGER
);
""")

cursor.execute("""
CREATE TABLE pedidos (
    id_pedido INTEGER PRIMARY KEY,
    id_cliente INTEGER,
    data_pedido TEXT,
    valor_total REAL,
    id_produto INTEGER,
    quantidade INTEGER,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto)
);
""")

# 3. Importar os dados dos arquivos CSV (usando utf-8-sig para evitar erro de BOM)
with open(os.path.join(PASTA_ATUAL, "vendas_clientes.csv"), mode="r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)
    clientes_rows = [
        (int(row["id_cliente"]), row["nome"], row["email"])
        for row in leitor
    ]
cursor.executemany(
    "INSERT INTO clientes (id_cliente, nome, email) VALUES (?, ?, ?);",
    clientes_rows
)

with open(os.path.join(PASTA_ATUAL, "vendas_produtos.csv"), mode="r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)
    produtos_rows = [
        (int(row["id_produto"]), row["nome"], row["categoria"], float(row["preco"]), int(row["estoque"]))
        for row in leitor
    ]
cursor.executemany(
    "INSERT INTO produtos (id_produto, nome, categoria, preco, estoque) VALUES (?, ?, ?, ?, ?);",
    produtos_rows
)

with open(os.path.join(PASTA_ATUAL, "vendas_pedidos.csv"), mode="r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)
    pedidos_rows = [
        (
            int(row["id_pedido"]),
            int(row["id_cliente"]),
            row["data_pedido"],
            float(row["valor_total"]),
            int(row["id_produto"]),
            int(row["quantidade"]),
        )
        for row in leitor
    ]
cursor.executemany(
    """
    INSERT INTO pedidos (id_pedido, id_cliente, data_pedido, valor_total, id_produto, quantidade)
    VALUES (?, ?, ?, ?, ?, ?);
    """,
    pedidos_rows
)

conexao.commit()
print(f"Tabelas carregadas com sucesso! Clientes: {len(clientes_rows)} | Produtos: {len(produtos_rows)} | Pedidos: {len(pedidos_rows)}\n")

# ==============================================================================
# CONSULTAS COM JOIN (EXEMPLOS E GABARITO DA AULA 07)
# ==============================================================================

print("--- 1. JOIN Clientes + Pedidos (5 primeiros registros) ---")
cursor.execute("""
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
LIMIT 5;
""")
for linha in cursor.fetchall():
    print(linha)

print("\n--- 2. JOIN Clientes + Pedidos + Produtos (5 primeiros registros) ---")
cursor.execute("""
SELECT c.nome AS cliente, pr.nome AS produto, p.quantidade, p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
LIMIT 5;
""")
for linha in cursor.fetchall():
    print(linha)

print("\n--- 3. Exercício 1: Pedidos com valor acima de R$ 1.000 (Top 5 maiores) ---")
cursor.execute("""
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
WHERE p.valor_total > 1000
ORDER BY p.valor_total DESC
LIMIT 5;
""")
for linha in cursor.fetchall():
    print(linha)

cursor.execute("SELECT COUNT(*) FROM pedidos WHERE valor_total > 1000;")
print("Total de pedidos > R$ 1.000:", cursor.fetchone()[0])

print("\n--- 4. Exercício 2: Total gasto por cliente (Top 5 clientes) ---")
cursor.execute("""
SELECT c.nome, COUNT(p.id_pedido) AS qtd_pedidos, ROUND(SUM(p.valor_total), 2) AS total_gasto
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nome
ORDER BY total_gasto DESC
LIMIT 5;
""")
for linha in cursor.fetchall():
    print(linha)

print("\n--- 5. Exercício 3: Faturamento por categoria de produto ---")
cursor.execute("""
SELECT pr.categoria, COUNT(p.id_pedido) AS qtd_vendas, ROUND(SUM(p.valor_total), 2) AS faturamento
FROM pedidos p
JOIN produtos pr ON p.id_produto = pr.id_produto
GROUP BY pr.categoria
ORDER BY faturamento DESC;
""")
for linha in cursor.fetchall():
    print(linha)

conexao.close()

import sqlite3
import csv
import os

# ==============================================================================
# AULA 07 - MODELAGEM DE DADOS, CHAVES (PK/FK) E JUNÇÕES (JOIN) COM SQLITE
# ==============================================================================
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PASTA_ATUAL, "vendas_online.db")

# 1. Conectar (ou criar) o banco de dados SQLite local
conexao = sqlite3.connect(DB_PATH)
cursor = conexao.cursor()

# Ativa a verificação de Chave Estrangeira (FK) no SQLite
cursor.execute("PRAGMA foreign_keys = ON;")

# 2. Criar tabelas com Chave Primária (PK) e Chave Estrangeira (FK)
cursor.execute("DROP TABLE IF EXISTS pedidos;")
cursor.execute("DROP TABLE IF EXISTS clientes;")
cursor.execute("DROP TABLE IF EXISTS produtos;")

cursor.execute("""
CREATE TABLE clientes (
    id_cliente INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    email TEXT
);
""")

cursor.execute("""
CREATE TABLE produtos (
    id_produto INTEGER PRIMARY KEY,
    nome TEXT NOT NULL,
    categoria TEXT,
    preco REAL,
    estoque INTEGER
);
""")

cursor.execute("""
CREATE TABLE pedidos (
    id_pedido INTEGER PRIMARY KEY,
    id_cliente INTEGER,
    data_pedido TEXT,
    valor_total REAL,
    id_produto INTEGER,
    quantidade INTEGER,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
    FOREIGN KEY (id_produto) REFERENCES produtos(id_produto)
);
""")

# 3. Importar os dados dos arquivos CSV (usando utf-8-sig para evitar erro de BOM)
with open(os.path.join(PASTA_ATUAL, "vendas_clientes.csv"), mode="r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)
    clientes_rows = [
        (int(row["id_cliente"]), row["nome"], row["email"])
        for row in leitor
    ]
cursor.executemany(
    "INSERT INTO clientes (id_cliente, nome, email) VALUES (?, ?, ?);",
    clientes_rows
)

with open(os.path.join(PASTA_ATUAL, "vendas_produtos.csv"), mode="r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)
    produtos_rows = [
        (int(row["id_produto"]), row["nome"], row["categoria"], float(row["preco"]), int(row["estoque"]))
        for row in leitor
    ]
cursor.executemany(
    "INSERT INTO produtos (id_produto, nome, categoria, preco, estoque) VALUES (?, ?, ?, ?, ?);",
    produtos_rows
)

with open(os.path.join(PASTA_ATUAL, "vendas_pedidos.csv"), mode="r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)
    pedidos_rows = [
        (
            int(row["id_pedido"]),
            int(row["id_cliente"]),
            row["data_pedido"],
            float(row["valor_total"]),
            int(row["id_produto"]),
            int(row["quantidade"]),
        )
        for row in leitor
    ]
cursor.executemany(
    """
    INSERT INTO pedidos (id_pedido, id_cliente, data_pedido, valor_total, id_produto, quantidade)
    VALUES (?, ?, ?, ?, ?, ?);
    """,
    pedidos_rows
)

conexao.commit()
print(
    f"Tabelas carregadas com sucesso! "
    f"Clientes: {len(clientes_rows)} | Produtos: {len(produtos_rows)} | Pedidos: {len(pedidos_rows)}\n"
)

# ==============================================================================
# DESAFIO 1 (Filtro + JOIN): Pedidos acima de R$ 1.000 (maior para o menor)
# ==============================================================================
print("=== DESAFIO 1: Pedidos acima de R$ 1.000 ===")
cursor.execute("""
SELECT
    c.nome AS cliente,
    p.data_pedido,
    ROUND(p.valor_total, 2) AS valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
WHERE p.valor_total > 1000
ORDER BY p.valor_total DESC;
""")
pedidos_altos = cursor.fetchall()
for cliente, data_pedido, valor_total in pedidos_altos:
    print(f"{cliente} | Data: {data_pedido} | R$ {valor_total:.2f}")
print(f"Total de pedidos acima de R$ 1.000: {len(pedidos_altos)}\n")

# ==============================================================================
# DESAFIO 2 (Ranking de Clientes): Total gasto por cliente (Top 5)
# ==============================================================================
print("=== DESAFIO 2: Top 5 clientes por valor total gasto ===")
cursor.execute("""
SELECT
    c.nome AS cliente,
    COUNT(p.id_pedido) AS qtd_pedidos,
    ROUND(SUM(p.valor_total), 2) AS total_gasto
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nome
ORDER BY total_gasto DESC
LIMIT 5;
""")
for posicao, (cliente, qtd_pedidos, total_gasto) in enumerate(cursor.fetchall(), start=1):
    print(f"{posicao}º {cliente} | {qtd_pedidos} pedido(s) | Total: R$ {total_gasto:.2f}")
print()

# ==============================================================================
# DESAFIO 3 (Bônus): Faturamento por categoria (Pedidos + Produtos)
# ==============================================================================
print("=== DESAFIO 3: Faturamento por categoria de produto ===")
cursor.execute("""
SELECT
    pr.categoria,
    COUNT(p.id_pedido) AS qtd_pedidos,
    COALESCE(SUM(p.quantidade), 0) AS unidades_vendidas,
    ROUND(SUM(p.valor_total), 2) AS faturamento_total
FROM pedidos p
JOIN produtos pr ON p.id_produto = pr.id_produto
GROUP BY pr.categoria
ORDER BY faturamento_total DESC;
""")
categorias = cursor.fetchall()
for posicao, (categoria, qtd_pedidos, unidades, faturamento) in enumerate(categorias, start=1):
    print(
        f"{posicao}º {categoria or 'Sem categoria'} | "
        f"Pedidos: {qtd_pedidos} | Unidades: {unidades} | Faturamento: R$ {faturamento:.2f}"
    )

if categorias:
    print(f"\nCategoria com maior faturamento: {categorias[0][0]} (R$ {categorias[0][3]:.2f})")

conexao.close()