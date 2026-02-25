import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt

dados = pd.read_csv('dados.csv')

ax = sns.histplot(dados.Altura, kde=False)

ax.set_title('Distribuição de Frequências - Altura', fontsize=18)
ax.set_xlabel('Metros', fontsize=14)
ax.set_ylabel('Contagem', fontsize=14)

ax.figure.set_size_inches(12,6)

plt.show()
