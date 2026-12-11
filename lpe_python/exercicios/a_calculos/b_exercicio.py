# Importando as bibliotecas necessárias.
from flask import request, jsonify, Blueprint

# Criando uma Blueprinnt (E auxilia na localização).
exercicio_2_bp = Blueprint("exercicio_2", __name__)

# Conteúdo desse exercício:
# CALCULAR ÁREA DO RETÂNGULO. ==============================================
@exercicio_2_bp.post("/calculo-area-retangulo")
def calculo_area_retangulo():

    # Pegar os valores no formato JSON.
    dados = request.get_json()

    largura = dados.get("largura")
    altura = dados.get("altura")

    resultado = largura * altura

    return jsonify({"ÁREA DO RETÂNGULO = ": resultado})