# Importando as bibliotecas necessárias.
from flask import request, jsonify, Blueprint

# Criando uma Blueprinnt (E auxilia na localização).
exercicio_5_bp = Blueprint("exercicio_5", __name__)

# Conteúdo desse exercício:
# CALCULAR CONSUMO DO COMBUSTÍVEL. ==============================================
@exercicio_5_bp.post("/consumo-combustivel")
def consumo_combustivel():

    # Pegar os valores no formato JSON.
    dados = request.get_json()

    distancia = dados.get("distancia")
    litros = dados.get("litros")

    resultado = distancia / litros


    return jsonify({"CONSUMO MÉDIO (KM/L )= ": resultado})