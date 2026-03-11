"""
Embora as medidas de posição forneçam uma sumarização bastante importante dos dados,
elas podem não ser suficientes para caracterizar conjuntos distintos, especialmente
quando as observações de determinada distribuição apresentarem dados muito dispersos.
"""

import pandas as pd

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

# print(df.mean())

# print(df.median())

# Notamos que a média e mediana das notas de Fulano e Sicrano são as mesmas,
# apesar da diferença de costância entre as notas, logo essas duas medidas não
# caracterizam muito bem o conjunto.

# Desvio médio absoluto

notas_fulano = df[["Fulano"]]  # Criamos um dataframe com as notas de Fulano

nota_media_fulano = notas_fulano.mean().iloc[0]

print(notas_fulano)

print(nota_media_fulano)

notas_fulano["Desvio"] = notas_fulano - nota_media_fulano

notas_fulano["|Desvio|"] = notas_fulano["Desvio"].abs()

print(notas_fulano)

# Calculando o Desvio médio absoluto de Fulano

print(notas_fulano["|Desvio|"].mean())

# Calculando o mesmo para Sicrano

notas_sicrano = df["Sicrano"]

print((notas_sicrano - notas_sicrano.mean()).abs().mean())

notas_sicrano["|Desvio|"] = (notas_sicrano - notas_sicrano.mean()).abs()

print(notas_sicrano)

