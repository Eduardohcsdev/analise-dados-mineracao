import pandas as pd

#puxa dados do arquivo CSV
df = pd.read_csv('../data/producao_mineral.csv')

# mostra os dados
df.head()

# Produção total por estado
producao_estado = df.groupby('estado')['producao_toneladas'].sum()
print(producao_estado)

# Valor total por minério
valor_minerio = df.groupby('minerio')['valor_milhoes'].sum()
print(valor_minerio)
