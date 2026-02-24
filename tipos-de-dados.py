import pandas as pd

dados = pd.read_csv('dados.csv')

# print(dados.head())

# 1. Tipos de dados

# Variáveis qualitativas ordinais (podem ser ordenas ou hierarquizadas)

print(sorted(dados['Anos de Estudo'].unique().tolist()))

# Variáveis qualitativas nominais (não podem ser ordenadas)

print(sorted(dados['UF'].unique().tolist()))

print(sorted(dados['Sexo'].unique().tolist()))

print(sorted(dados['Cor'].unique().tolist()))

# Variáveis quantitativas discretas (contagens, assumem númeross inteiros)
# Exemplo: Número de filhos, quantidade de carros, idade inteira

print(dados['Idade'].min(), dados['Idade'].max())

# Variáveis quantitativas contínuas (medições, assumem números reais)
# Exemplo: Altura, peso, salário, idade contínua

print(dados['Altura'].min(), dados['Altura'].max())
print(dados['Renda'].min(), dados['Renda'].max())
