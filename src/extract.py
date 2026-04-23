import pandas as pd


def extract():
    """
    Função responsável por extrair (ler) os dados brutos.

    Lê o arquivo CSV do diretório data/raw e
    converte para um DataFrame do pandas.
    """

    # leitura do arquivo CSV
    df = pd.read_csv("data/raw/listings.csv")

    # exibe as primeiras linhas para validação
    print(df.head())

    # retorna o DataFrame para as próximas etapas do pipeline
    return df
