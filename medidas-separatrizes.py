# ---- MEDIDAS SEPARATRIZES ----

# São algumas medidas de posição semelhantes à mediana, embora não sejam medidadas
# de tendência central. Enquanto a mediana divide a distribuição em duas partes iguais
# Os QUARTIS dividem em quatro partes iguais, os DECIS em dez partes e os CENTRIS em cem.

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import scipy 

dados = pd.read_csv('dados.csv')

# Função quantile():
# utilizada para calcular os quantis de um conjunto de dados (quartis, decis ou percentis)
# divide os valores em partes iguais


# 1. Mediana (Q2 - 50%): Padrão (q=0.5)
print(dados.Renda.quantile())

# 2. Quartis (Q1 - 25%, Q2 = 50%, Q3 = 75%)
print(dados.Renda.quantile([0.25, 0.5, 0.75]))

# 3. Decis
decis = [i / 10 for i in range(1, 10)]

print(dados.Renda.quantile(decis))

# 4. Centris
centris = [i / 100 for i in range(1, 100)]

print(dados.Renda.quantile(centris))

# Modificando alguns nomes no DataFrame
dados['Sexo'] = dados['Sexo'].map(
    {0: 'Masculino',
     1: 'Feminino'}
)

# Plotando o gráfico acumulado

# ax = sns.displot(
#     dados.Idade,
#     kind='hist',
#     cumulative=True,
#     kde=True,
#     height=6,
#     aspect=14/6
# )

# # Ajustando títulos e rótulos
# ax.fig.suptitle('Distribuição de Frequências Acumulada', fontsize=18)
# ax.set_axis_labels('Anos', 'Acumulado')

# bx = sns.boxplot(
#     x='Altura',
#     y='Sexo',
#     data=dados,
#     orient='h'
# )

# bx.set_title('Altura')
# bx.set_xlabel('Metros')

# Análise de Renda por sexo e anos de estudo

# bx = sns.boxplot(
#     x='Renda',
#     y='Sexo',
#     data=dados.query('Renda < 10000'),
#     orient='h'
# )

# bx.figure.set_size_inches(12,4)
# bx.set_title('Renda')
# bx.set_xlabel('R$')

bx = sns.boxplot(
    x='Anos de Estudo',
    y='Sexo',
    data=dados,
    orient='h'
)

bx.figure.set_size_inches(12, 4)
bx.set_title('Anos de Estudo')
bx.set_xlabel('Anos')

plt.show()
