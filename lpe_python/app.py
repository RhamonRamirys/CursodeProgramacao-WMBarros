# Arquivo index para iniciar o projeto no Container do Docker.
from flask import Flask, jsonify, request, send_from_directory

# ==========================================
# IMPORTAÇÃO DAS BLUEPRINTS - EXEMPLOS
# ==========================================
from exemplos.calculos.calculadora_python import calculadora_bp
from exemplos.colecoes.condicionais.condicionais_python import condicionais_calculos_bp 
from exemplos.colecoes.condicionais.media_python import media_bp
from exemplos.laco_repeticao.laco_repeticao_python import laco_repeticao_bp
from exemplos.colecoes.exemplo_colecoes_python import carrinho_compra_bp

# Renomeada para evitar conflito com a Blueprint dos exercícios
from exemplos.gerir_arquivos.exemplo_gerar_arquivos_python import arquivos_bp as arquivos_exemplos_bp

from exemplos.api.cotacao_dolar_python import api_bp

# ==========================================
# IMPORTAÇÃO DAS BLUEPRINTS - EXERCÍCIOS
# ==========================================
from exercicios.a_calculos.a_exercicio import exercicio_1_bp
from exercicios.a_calculos.b_exercicio import exercicio_2_bp
from exercicios.a_calculos.c_exercicio import exercicio_3_bp
from exercicios.a_calculos.d_exercicio import exercicio_4_bp
from exercicios.a_calculos.e_exercicio import exercicio_5_bp

from exercicios.b_colecoes.a_exercicio import colecoes_bp
from exercicios.b_colecoes.b_exercicio import colecoes_ganhos_bp
from exercicios.b_colecoes.c_exercicio import colecoes_login_bp

from exercicios.c_condicionais.a_exercicio import operadores_calculos_bp_1
from exercicios.c_condicionais.b_exercicio import operadores_calculos_bp_2
from exercicios.c_condicionais.c_exercicio import operadores_calculos_bp_3
from exercicios.c_condicionais.d_exercicio import operadores_calculos_bp_4
from exercicios.c_condicionais.e_exercicio import operadores_calculos_bp_5

from exercicios.d_laco_repeticao.a_exercicio import laco_repeticao_bp_1
from exercicios.d_laco_repeticao.b_exercicio import laco_repeticao_bp_2

# Renomeada para evitar conflito com a Blueprint dos exemplos
from exercicios.e_manipular_arquivos.a_exercicio import arquivos_bp as arquivos_exercicios_bp

# ==========================================
# CRIAÇÃO DA APLICAÇÃO FLASK
# ==========================================
app = Flask(__name__)

# ==========================================
# REGISTRO DAS BLUEPRINTS - EXEMPLOS
# ==========================================
app.register_blueprint(calculadora_bp)
app.register_blueprint(condicionais_calculos_bp)
app.register_blueprint(media_bp)
app.register_blueprint(laco_repeticao_bp)
app.register_blueprint(carrinho_compra_bp)
app.register_blueprint(arquivos_exemplos_bp)
app.register_blueprint(api_bp)

# ==========================================
# REGISTRO DAS BLUEPRINTS - EXERCÍCIOS
# ==========================================
app.register_blueprint(exercicio_1_bp)
app.register_blueprint(exercicio_2_bp)
app.register_blueprint(exercicio_3_bp)
app.register_blueprint(exercicio_4_bp)
app.register_blueprint(exercicio_5_bp)

app.register_blueprint(colecoes_bp)
app.register_blueprint(colecoes_ganhos_bp)
app.register_blueprint(colecoes_login_bp)

app.register_blueprint(operadores_calculos_bp_1)
app.register_blueprint(operadores_calculos_bp_2)
app.register_blueprint(operadores_calculos_bp_3)
app.register_blueprint(operadores_calculos_bp_4)
app.register_blueprint(operadores_calculos_bp_5)

app.register_blueprint(laco_repeticao_bp_1)
app.register_blueprint(laco_repeticao_bp_2)

app.register_blueprint(arquivos_exercicios_bp)

# ==========================================
# ROTAS PRINCIPAIS
# ==========================================
@app.get("/primeira-chamada")
def primeiro_teste():
    return "Projeto Flask funcionando!"

@app.get("/segunda-chamada")
def segundo_teste():
    return "Seja bem vindo(a) ao curso de Lógica de Programação com Python!"

# ==========================================
# EXECUÇÃO LOCAL
# ==========================================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
