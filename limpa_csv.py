import pandas as pd
import numpy as np

CSV_PATH = "data/fitness.csv"

def lerCSV():
    print("\n Ler CSV ")
    df = pd.read_csv(CSV_PATH, sep=';', engine='python', encoding='utf-8')
    print(df.head(3).to_string(index=False))
    return df

def criarSubconjunto(df):
    print("\n Criar Subconjunto ")
    subset = df[['ID', 'Date', 'Calories']].copy()
    print(subset.head(5).to_string(index=False))
    return subset

def configurarMaxRows(df):
    print("\n Configurar max_rows ")
    pd.options.display.max_rows = 9999
    print(df.to_string(index=False))

def exibirPrimeirasUltimas(df):
    print("\n Exibir Primeiras e Últimas Linhas ")
    print("Primeiras 10:")
    print(df.head(10).to_string(index=False))
    print("\nÚltimas 10:")
    print(df.tail(10).to_string(index=False))

def exibirInformacoes(df):
    print("\n Informações Gerais ")
    df.info()
    print("\nShape:", df.shape)
    print("\nNulos por coluna:\n", df.isna().sum())
    print("\nTipos:\n", df.dtypes)
    mem_bytes = df.memory_usage(deep=True).sum()
    print(f"\nMemória total ~ {mem_bytes/1024:.2f} KB")

def trabalhoPratico(df_original):
    print("\n Trabalho Prático ")
    df = df_original.copy()

   
    mask = df['Date'].notna()
    df.loc[mask, 'Date'] = (
        df.loc[mask, 'Date']
        .astype(str)
        .str.replace("'", "", regex=False)
        .str.strip()
    )

    
    df['Calories'] = pd.to_numeric(df['Calories'], errors='coerce').fillna(0)

    
    df['Date'] = df['Date'].replace({np.nan: '1900/01/01'})

    
    try:
        _ = pd.to_datetime(df['Date'], format="%Y/%m/%d")
    except Exception:
        
        df.loc[df['Date'] == '1900/01/01', 'Date'] = np.nan

    
    df['Date'] = df['Date'].replace({'20201226': '2020/12/26'})

    
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce', format="%Y/%m/%d")

   
    before = len(df)
    df = df.dropna(subset=['Date']).reset_index(drop=True)
    after = len(df)

    print(f"Linhas removidas: {before - after}")
    print("\nDataFrame final (5 primeiras linhas):")
    print(df.head(5).to_string(index=False))

    return df

def main():
    df = lerCSV()
    criarSubconjunto(df)
    configurarMaxRows(df)
    exibirPrimeirasUltimas(df)
    exibirInformacoes(df)
    df_final = trabalhoPratico(df)
    df_final.to_csv("fitness_clean.csv", sep=';', index=False, encoding='utf-8')
    print("\nArquivo final salvo como 'fitness_clean.csv'")

if __name__ == '__main__':
    main()
