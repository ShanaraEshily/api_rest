#Data: 25/02/2026

import requests

url_api = "https://servicodados.ibge.gov.br/api/v1/localidades/estados/"

response = requests.get(url_api)

result = response.json()

#print(result[0])

#print("_________________________")

#Exemplo: imprimir

for r in result:
    print(r["sigla"], "-", r["nome"], "-", r["regiao"])
    print(r["sigla"], "-", r["nome"], "-", r["regiao"]["nome"])
    print(r["sigla"], "-", r["nome"], "-", r["regiao.nome"])