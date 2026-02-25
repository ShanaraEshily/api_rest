#Data: 25/02/2026

import requests

url_api = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

#Exemplo de autenticação

headers = {"Authorization": "Bearer MEU_TOKEN"}

response = requests.get(url_api, headers=headers)