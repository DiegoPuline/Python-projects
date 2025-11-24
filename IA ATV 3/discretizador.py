from sklearn.preprocessing import KBinsDiscretizer
from sklearn.datasets import load_iris
import pandas as pd
import matplotlib.pyplot as plt

iris = load_iris()

X_petal_length = iris.data[:, 2].reshape(-1, 1)

qtd_de_intervalos = 5

mesma_largura = KBinsDiscretizer(n_bins=qtd_de_intervalos, encode='ordinal', strategy='uniform')
mesma_frequencia = KBinsDiscretizer(n_bins=qtd_de_intervalos, encode='ordinal', strategy='quantile')

petal_length_largura = mesma_largura.fit_transform(X_petal_length).flatten()
petal_length_frequencia = mesma_frequencia.fit_transform(X_petal_length).flatten()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(petal_length_largura, bins=range(qtd_de_intervalos + 1), color='skyblue', edgecolor='black', rwidth=0.8)
axes[0].set_title('Discretização - Mesma Largura')
axes[0].set_xlabel('Bin')
axes[0].set_ylabel('Frequência')
axes[0].set_xticks(range(qtd_de_intervalos))

axes[1].hist(petal_length_frequencia, bins=range(qtd_de_intervalos + 1), color='salmon', edgecolor='black', rwidth=0.8)
axes[1].set_title('Discretização - Mesma Quantidade')
axes[1].set_xlabel('Bin')
axes[1].set_ylabel('Frequência')
axes[1].set_xticks(range(qtd_de_intervalos))

plt.tight_layout()
plt.show()

