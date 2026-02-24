import pandas as pd

dados = pd.read_csv('dados.csv')

# Distribuição de frequências para variáveis qualitativas

# Método 1 (value.counts())

frequencia = dados['Sexo'].value_counts()

percentual = dados['Sexo'].value_counts(normalize=True) * 100

dist_freq_qualitativas = pd.DataFrame(
    {'Frequência': frequencia,
     'Percentual (%)': percentual}
)

dist_freq_qualitativas.rename_axis(None, inplace=True)
dist_freq_qualitativas.rename(index={0: 'Masculino', 1: 'Feminino'}, inplace=True)
dist_freq_qualitativas.rename_axis('Sexo', axis='columns', inplace=True)

print(dist_freq_qualitativas)

# Método 2 (crosstab())

sexo = {0: 'Masculino',
        1: 'Feminino'}

cor = {0: 'Indígena',
       2: 'Branco',
       4: 'Preta',
       6: 'Amarela',
       8: 'Parda',
       9: 'Sem declaração'}

# Usando a função crosstab() para cruzar as informações das colunas'Sexo' e 'Cor'
met2_frequencia = pd.crosstab(
    dados['Sexo'],
    dados['Cor']
)

# Renomeando as linhas
met2_frequencia.rename(index=sexo, inplace=True)

# Renomeando as colunas
met2_frequencia.rename(columns=cor, inplace=True)

print(met2_frequencia)

# Mesma função para o percentual
met2_percentual = pd.crosstab(
    dados['Sexo'],
    dados['Cor'],
    normalize=True
) * 100

met2_percentual.rename(index=sexo, inplace=True)

met2_percentual.rename(columns=cor, inplace=True)

print(met2_percentual)

# Aggfunc
met2_percentual = pd.crosstab(
    dados['Sexo'],
    dados['Cor'],
    aggfunc='mean',
    values=dados['Renda']
)

met2_percentual.rename(index=sexo, inplace=True)

met2_percentual.rename(columns=cor, inplace=True)

print(met2_percentual)
