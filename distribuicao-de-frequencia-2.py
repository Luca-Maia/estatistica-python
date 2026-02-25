import pandas as pd
import numpy as np
from matplotlib import pyplot as plt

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

# Adicionar labels
labels2 = [
    "Até 11 mil R$",
    "11 a 23 mil R$",
    "23 a 35 mil R$",
    "35 a 47 mil R$",
    "47 a 58 mil R$",
    "58 a 70 mil R$",
    "70 a 82 mil R$",
    "82 a 94 mil R$",
    "94 a 105 mil R$",
    "105 a 117 mil R$",
    "117 a 129 mil R$",
    "129 a 141 mil R$",
    "141 a 152 mil R$",
    "152 a 164 mil R$",
    "164 a 176 mil R$",
    "176 a 188 mil R$",
    "188 a 200 mil R$",
]

# Usando a Regra de Sturges para definir o número de classes

n = dados.shape[0]

k = 1 + (10/3) * np.log10(n)

k = int(k.round(0))

faixas2 = pd.cut(
    x=dados['Renda'],
    bins=k,
    labels=labels2,
    include_lowest=True
)

frequencia2 = faixas2.value_counts(sort=False)
percentual2 = faixas2.value_counts(sort=False, normalize=True) * 100

dist_freq_quantitativas_amplitude_fixa = pd.DataFrame(
    {'Frequência': frequencia2,
     'Percentual (%)': percentual2}
)

dist_freq_quantitativas_amplitude_fixa.rename_axis(None, inplace=True)
dist_freq_quantitativas_amplitude_fixa.rename_axis('Faixa de Renda', axis='columns', inplace=True)

print(dist_freq_quantitativas_amplitude_fixa)

dist_freq_quantitativas['Frequência'].plot.bar(width=1, color='blue', alpha=0.2, figsize=(12,6))

plt.show()
