import pandas as pd
from pathlib import Path

PATH = Path(__file__).parent

caminho_arquivo = PATH/'dados'/'patients.csv'

df = pd.read_csv(caminho_arquivo)



df['arrival_date'] = pd.to_datetime(df['arrival_date'])
df['departure_date'] = pd.to_datetime(df['departure_date'])
df['duration of stay'] = (df['departure_date'] - df['arrival_date']).dt.days 

print(df.head(5))

pacientes_idosos = df[df['age']>65]
print('-' * 100)
print(f'\n Quantidade de pacientes idosos é {len(pacientes_idosos)}')

cirurgia_alta_satisfacao = df[(df['service'] == 'surgery') & (df['satisfaction'] > 90)]
print('-' * 100)
print('\nPacientes de cirurgia com alta satisfação')
print(cirurgia_alta_satisfacao)

longa_estadia = df[df['duration of stay'] > 10]
print('-' * 100)
print('\nPacientes com estadia maior que 10 dias ')
print(longa_estadia)

print('-' * 100 )
media_por_servico = df.groupby('service')[['age','satisfaction']].mean().sort_values(by='satisfaction',ascending=False)
print('\nMedia de idade e Satisfação por serviço ')
print(media_por_servico)

print('-' * 100)
contagem_por_servico = df['service'].value_counts()
print("\nNúmero de pacientes por serviço:")
print(contagem_por_servico)
