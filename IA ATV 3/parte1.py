from sklearn.datasets import fetch_openml

import pandas as pd

# Carregamento dos dados
data = fetch_openml("adult", version=2, as_frame=True)
df = data.frame

# Remove linhas com valores faltantes
df = df.dropna()

# Mapeia "class" em "income" para facilitar seguir o enunciado
df["income"] = df["class"].map({'>50K': 1, '<=50K': 0})

print(df.head())

print(df.dtypes)

print("\n")

print(df["income"].value_counts())