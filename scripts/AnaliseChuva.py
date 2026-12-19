import pandas as pd

caminho = "C:/Users/rdias/OneDrive/Documentos/Analise de Chuvas 25/analise_chuva/dados_chuva_25.csv"
df = pd.read_csv(caminho, sep=";", encoding="utf-8", decimal=",")


df = df.iloc[:-1].reset_index(drop=True)
df["Data"] = pd.to_datetime(df["Data"], format='%d/%m/%y',dayfirst=True)
print(df.dtypes)
#print(df.shape)
#print(df.tail())
#print(df.columns)

faltantes = df[df[" Chuva (mm)"].isna()]

dia_inicio_nan = faltantes.iloc[0]
dia_fim_nan = faltantes.iloc[-1]

print("Inicio do período sem dados:")
print(dia_inicio_nan)
print("Fim do período sem dados:")
print(dia_fim_nan)

'''sem dados da estacao meteorologica
    do dia 06/06/2025
    até o dia 15/09/2025
'''

intervalo_sem_dados = df.iloc[156:258]
print("Intervalo sem dados:")
print(intervalo_sem_dados)
#print(intervalo_sem_dados.to_string())


df["Mes"] = df["Data"].dt.to_period("M")

chuva_por_mes = df.groupby("Mes")[" Chuva (mm)"].sum()
print(chuva_por_mes)

chuva_por_mes.to_csv("resumo_mensal_inmet25.csv", sep=";", decimal=",")




