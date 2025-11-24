from sklearn.model_selection import train_test_split

from sklearn.preprocessing import OneHotEncoder

from sklearn.compose import ColumnTransformer

from sklearn.linear_model import LogisticRegression

from sklearn.pipeline import Pipeline

from sklearn.metrics import accuracy_score

from sklearn.datasets import fetch_openml

import pandas as pd

import numpy as np

data = fetch_openml("adult", version=2, as_frame=True)

df = data.frame

# Remove linhas com valores faltantes
df = df.dropna()

# Mapeia "class" em "income" para facilitar seguir o enunciado
df["income"] = df["class"].map({'>50K': 1, '<=50K': 0})

# Dropa ambos
X = df.drop(["income", "class"], axis=1)

y = df["income"]

# Adicionando manualmente as colunas categóricas e numéricas
cat_cols = [
    "workclass", "education", "marital-status", "occupation",
    "relationship", "race", "sex", "native-country"
]
num_cols = ["age", "fnlwgt", "education-num", "capital-gain", "capital-loss", "hours-per-week"]

# Garantindo que todas as colunas categóricas sejam string
for col in cat_cols:
    X[col] = X[col].astype(str)

# Preprocessamento e pipeline
preprocessor = ColumnTransformer([
    ("onehot", OneHotEncoder(handle_unknown="ignore"), cat_cols)
], remainder="passthrough")

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=200))
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)

print("\nAcurácia:", accuracy_score(y_test, y_pred))