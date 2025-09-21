from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["geo_db"]
colecao = db["locais"]

def inserir_local(nome_local, cidade, latitude, longitude, descricao):
    documento = {
        "nome_local": nome_local,
        "cidade": cidade,
        "coordenadas": {
            "latitude": latitude,
            "longitude": longitude
        },
        "descricao": descricao
    }
    colecao.insert_one(documento)

def listar_locais(cidade=None):
    if cidade:
        return list(colecao.find({"cidade": cidade}))
    return list(colecao.find())
