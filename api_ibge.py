#Data: 25/02/2025

#Validar status da API antes de iterar

#import requests

#url_api = "https://servicodados.ibge.gov.br/api/v1/localidades/estados/" #Chamada da API filtro regional

#response = requests.get(url_api)

#data = response.json()

#if response.status_code != 200:
#    print("Erro na API:", response.status_code)
#else:
#    print("Conexão efetuada com sucesso. O servidor retornou:", response.status_code)

#----------------------------------------------------

import requests
import pandas as pd

def get_estados_por_regiao(sigla):
    url_api = f"https://servicodados.ibge.gov.br/api/v1/localidades/regioes/{sigla}/estados/"
    #url_api = "https://servicodados.ibge.gov.br/sp/municipios"
    response = requests.get(url_api)

    #if response.status_code == 200:
    try: 
        #Lista de Dicionário
        data = response.json()
        #JSON -> DataFrame já com colunas alinhadas (região.*)
        new_data = pd.json_normalize(data)
        #Seleciona colunas úteis e renomeia para nomes simples
        new_data = new_data [["id", "sigla", "nome", "regiao.id", "regiao.sigla", "regiao.nome"]].rename(columns={
                            "id": "id_estado",
                            "sigla": "uf",
                            "nome": "estado",
                            "regiao.id": "id_regiao",
                            "regiao.sigla": "regiao_sigla",
                            "regiao.nome": "regiao_nome"
                        })
        #Converte para DataFrame Pandas para melhor visualização
        df = pd.DataFrame(new_data)
        return df
#    elif response.status_code == 503:
#        return "Erro no servidor"
#    else:
#        return "Erro na conexão!", response.status_code

    except:
        return "Erro na conexão!", response.status_code

#Exemplo: Buscar estados do Brasil por sigla da região
estados = get_estados_por_regiao("NE")
#print(estados[["sigla", "nome"]].head())
print(estados[["uf", "estado", "regiao_nome"]].head())
print(estados)

estados.to_csv("dados_tratados.csv", index=False)
print("Arquivo salvo: dados_tratados.csv")