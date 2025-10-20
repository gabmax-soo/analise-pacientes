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
print(f'\n Quantidade de pacientes idosos é ')
print(pacientes_idosos)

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

caminho_saida = PATH/'dados'/'analise_pacientes.xlsx'

with pd.ExcelWriter(caminho_saida) as writer:
    df.to_excel(writer, sheet_name= 'Dados Completos', index=False)

    pacientes_idosos.to_excel(writer, sheet_name= 'Pacientes Idosos', index=False )

    cirurgia_alta_satisfacao.to_excel(writer, sheet_name='Cirurgia Alta Satisfação', index=False)

    longa_estadia.to_excel(writer,sheet_name='Longa Estadia',index=False)

    media_por_servico.to_excel(writer, sheet_name='Media por Servico')

    contagem_por_servico.to_excel(writer,sheet_name='Contagem por Servico') 

print('\n Exportação feita com sucesso.')   