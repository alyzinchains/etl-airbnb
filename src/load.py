import sqlite3

def load(df):
"""
    Carrega os dados tratados em um banco SQLite.
    """

#cria/conecta ao banco
conn = sqlite3.connect("airbnb.db")

#salva o dataframe como tabela
df.to_sql("listings", conn, if_exists="replace", index=False)

#fecha conexão
conn.close()

print("Dados carregados no banco com sucesso!")