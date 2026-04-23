def transform(df):
    """
    Função responsável por limpar os dados.
    """

    # remove duplicados
    df = df.drop_duplicates()

    # trata preço
    df["price"] = df["price"].replace("[\$,]", "", regex=True).astype(float)

    # trata nulos
    df["reviews_per_month"] = df["reviews_per_month"].fillna(0)

    return df
