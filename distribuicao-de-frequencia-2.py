import pandas as pd
import numpy as np

dados = pd.read_csv('dados.csv')

# Distribuição de frequências para variáveis quantitativas (classes personalizadas)

# 1. Especificar os limites de cada classe

classes = [0, 1576, 3152, 7880, 15760, 200000]

labels = ['E', 'D', 'C', 'B', 'A']

# 2. Criar a tabela de frequências

faixas = pd.cut(
    x=dados['Renda'],
    bins=classes,
    labels=labels,
    include_lowest=True
)

frequencia = faixas.value_counts()

percentual = faixas.value_counts(normalize=True).mul(100)

dist_freq_quantitativas = pd.DataFrame(
    {'Frequência': frequencia,
     'Porcentagem (%)': percentual}
).sort_index(ascending=False)

dist_freq_quantitativas.index.name = None
dist_freq_quantitativas.rename_axis('Classe', axis='columns', inplace=True)

print(dist_freq_quantitativas)

# Distribuição de frequências para variáveis quantitativas (classes de amplitude fixa)

# Usando a Regra de Sturges para definir o número de classes

n = dados.shape[0]

k = 1 + (10/3) * np.log10(n)

k = int(k.round(0))

faixas2 = pd.cut(
    x=dados['Renda'],
    bins=k,
    include_lowest=True
)


