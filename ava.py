#Data: 26/02/2026

#Consumir dados reais de uma API usando Python
#Interpretar JSON e converter em DataFrame
#Tratar dados (renomear, selecionar, criar novas colunas)
#Exportar o resultado final em CSV
#Documentar o que foi feito com clareza

import requests
import pandas as pd

def get_ddd_por_regiao(ddd):
    url_api = f"https://brasilapi.com.br/api/ddd/v1/{ddd}"
    #Utilizando request
    response = requests.get(url_api)

    #Validação de status_code
    if response.status_code == 200:
        print("Requisição concluída")
    else:
        print(f"Requisição invália: {response.status_code}")
        return None

    dados = response.json()

    #Tranformando em DataFrame
    df = pd.json_normalize(dados)

    #Tratamento de dados
    df = df[["state", "cities"]].rename(columns={
        "state": "estado",
        "cities": "cidades"
    })

    #Ordenando em ordem alfabética pelo estado
    df_reformulado = df.sort_values(by="estado")

    return df_reformulado

#Filtro de dados
ddd = get_ddd_por_regiao("11")

if ddd is not None:
    print(ddd)

#Conversão para CSV
ddd.to_csv("ddds_brasileiros.csv", index=False)
print("Arquivo salvo: ddds_brasileiros")