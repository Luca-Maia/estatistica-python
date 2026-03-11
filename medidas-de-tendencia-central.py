import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt

dados = pd.read_csv("dados.csv")

df = pd.DataFrame(
    data={
        "Fulano": [8, 10, 4, 8, 6, 10, 8],
        "Beltrano": [10, 2, 0.5, 1, 3, 9.5, 10],
        "Sicrano": [7.5, 8, 7, 8, 8, 8.5, 7],
    },
    index=[
        "Matemática",
        "Português",
        "Inglês",
        "Geografia",
        "História",
        "Física",
        "Química",
    ],
)

df.rename_axis("Matérias", axis="columns", inplace=True)

# print(df)

# print(df['Fulano'].mean())

media_de_renda_por_sexo = dados.groupby(["Sexo"])["Renda"].mean()

# print(media_de_renda_por_sexo)

notas_fulano = df["Fulano"]

# notas_fulano = notas_fulano.sort_values()

# notas_fulano = notas_fulano.reset_index()

# # print(notas_fulano)

# n = (notas_fulano.shape[0])

# elemento_mediano = (n + 1) / 2

# print(notas_fulano.loc[elemento_mediano - 1])

# print(notas_fulano.median())

# notas_beltrano = df["Beltrano"].sample(6, random_state=101)

# notas_beltrano = notas_beltrano.sort_values()

# notas_beltrano = notas_beltrano.reset_index(drop=True)

# n = notas_beltrano.shape[0]

# mediana = (notas_beltrano[n//2] + notas_beltrano[n//2 - 1]) / 2

# print(mediana)

# print(notas_beltrano)

# ---- MODA ----

# print(df)

# print(df.mode())

# ---- RELAÇÃO ENTRE MÉDIA, MEDIANA E MODA ----

ax = sns.displot(dados['Anos de Estudo'], kind='hist', kde=True)
ax.figure.set_size_inches(12, 6)

moda = dados["Anos de Estudo"].mode()

mediana = dados["Anos de Estudo"].median()

media = dados["Anos de Estudo"].mean()

print(moda)
print(mediana)
print(media)

print(mediana<media<moda)

plt.show()
