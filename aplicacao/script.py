import pandas as pd
from pathlib import Path

PATH = Path(__file__).parent

caminho_arquivo = PATH/'dados'/'patients.csv'

df_original = pd.read_csv(caminho_arquivo)

print(df_original.head())
