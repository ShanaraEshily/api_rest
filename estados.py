#Data: 24/02/2026

import requests
import json

#Exemplo: IBGE - lista de estados
url =  "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

# 2) Requisição GET
r = requests.get(url)

dados = r.json() #Dados -> lista de dicionários
primeiro = dados[0]
print(primeiro)