#Data: 24/02/2026

#Objetivo:
# 1) Tranformar JSON (lista de estados) em DataFrame
# 2) "Achatar" o objeto 'regiao' (colunas aninhadas)
# 3) Selecionar e renomear colunas
# 4) Criar colunas simples

import requests
import json
import pandas as pd

url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados/"

r = requests.get(url)
dados = r.json() #lista de dicionários

# 1) JSON -> DataFrame já com colunas aninhadas (regiao.*)
# Utilizar função json_normalize do pandas para os dados:

df = pd.json_normalize(dados)

print(df)

#2) Selecionar colunas úteis e renomear para nomes simples

df = df [["id", "sigla", "nome", "regiao.id", "regiao.sigla", "regiao.nome"]].rename(columns={
    "id": "id_estado",
    "sigla": "uf",
    "nome": "estado",
    "regiao.id": "id_regiao",
    "regiao.sigla": "regiao_sigla",
    "regiao.nome": "regiao_nome"
})

print(df)

# 3) Criar nova coluna:  tamanho do nome do estado

df["tamanho_nome"] = df["estado"].astype(str).str.lec()

#print(df.head())

#print("Total de estados:", len(df))

# 4) Ordenação crescente

df_ordenado = df.sort_values(by="tamanho_nome", ascending=True)

print(df_ordenado)

# 5) Exportar para CSV

df.to_csv("dados_brutos.csv", index=False)

print("Arquivo salvo: dados_brutos.csv")