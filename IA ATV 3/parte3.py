from sklearn.model_selection import train_test_split

from sklearn.metrics import accuracy_score

from sklearn.datasets import fetch_openml

from sklearn.linear_model import LogisticRegression

from sklearn.preprocessing import OneHotEncoder

from sklearn.compose import ColumnTransformer

import numpy as np

data = fetch_openml("adult", version=2, as_frame=True)

df = data.frame

# Mapeia "class" em "income" para facilitar seguir o enunciado
df["income"] = df["class"].map({'>50K': 1, '<=50K': 0})

# Dropa ambos
X = df.drop(["income", "class"], axis=1)

y = df["income"]

# Garante que todas as colunas categóricas sejam string
for col in X.select_dtypes(include=["object", "category"]).columns:
    X[col] = X[col].astype(str)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

categorical = X_train.select_dtypes(include="object").columns.tolist()

# Preprocessamento
preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical)
], remainder="passthrough")

# Treinamento e avaliação
X_train_enc = preprocessor.fit_transform(X_train)
X_test_enc = preprocessor.transform(X_test)

# Logistic Regression e predição
model = LogisticRegression(max_iter=1000)
model.fit(X_train_enc, y_train)
y_pred = model.predict(X_test_enc)

mask_male = X_test["sex"] == "Male"
mask_female = X_test["sex"] == "Female"

acc_male = accuracy_score(y_test[mask_male], y_pred[mask_male])
acc_female = accuracy_score(y_test[mask_female], y_pred[mask_female])

# Proporção de predição
rate_high_male = np.mean(y_pred[mask_male] == 1)
rate_high_female = np.mean(y_pred[mask_female] == 1)

print(f"\nAcurácia homens: {acc_male:.3f}")
print(f"Acurácia mulheres: {acc_female:.3f}")
print(f"Proporção predita >50K (homens): {rate_high_male:.3f}")
print(f"Proporção predita >50K (mulheres): {rate_high_female:.3f}")