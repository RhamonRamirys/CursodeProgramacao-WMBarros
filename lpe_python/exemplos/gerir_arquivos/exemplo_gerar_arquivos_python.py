from flask import Blueprint, request, jsonify
import os

arquivos_bp = Blueprint("arquivos", __name__)

DIRETORIO_ARQUIVOS = "arquivos/arq_gerados"


# Verificando se existe um arquivo com nome repetido.
def verificar_arquivo(caminho_completo):
    if not os.path.exists(caminho_completo):
        return False

    return True


# Validando o nome do arquivo.
def validar_nome_arquivo(nome):
    if not nome or nome.strip() == "":
        return False

    # Impede caminhos de outras pastas.
    if os.path.basename(nome) != nome or nome in (".", ".."):
        return False

    return True


# Criando os arquivos =================================================
@arquivos_bp.post("/criar-arquivos")
def criar():
    try:
        dados = request.get_json()

        if not isinstance(dados, dict):
            return jsonify({
                "status": "erro",
                "mensagem": "Envie os dados no formato JSON!"
            }), 400

        nome_arquivo = dados.get("nome", "").strip()
        conteudo = dados.get("conteudo", "").strip()

        if not validar_nome_arquivo(nome_arquivo) or conteudo == "":
            return jsonify({
                "status": "erro",
                "mensagem": "Informar o NOME e o CONTEÚDO do arquivo!"
            }), 400

        # Caso a pasta não exista, ela será criada.
        if not os.path.exists(DIRETORIO_ARQUIVOS):
            os.makedirs(DIRETORIO_ARQUIVOS)

        caminho_completo = os.path.join(
            DIRETORIO_ARQUIVOS, nome_arquivo
        )

        # Verificando se o arquivo já existe.
        if verificar_arquivo(caminho_completo):
            return jsonify({
                "status": "erro",
                "mensagem": f"O arquivo '{nome_arquivo}' já existe!"
            }), 400

        with open(caminho_completo, "w", encoding="utf-8") as arquivo:
            arquivo.write(conteudo)

        return jsonify({
            "status": "sucesso",
            "mensagem": f"Arquivo '{nome_arquivo}' criado com sucesso!"
        }), 201

    except Exception as e:
        return jsonify({
            "status": "erro",
            "mensagem": f"Erro ao criar o arquivo: {str(e)}"
        }), 500


# Listagem dos arquivos ===============================================
@arquivos_bp.get("/listar-arquivos")
def listar():
    try:
        # Verificando se a pasta existe.
        if not os.path.exists(DIRETORIO_ARQUIVOS):
            return jsonify({
                "status": "sucesso",
                "arquivos": []
            }), 200

        arquivos = os.listdir(DIRETORIO_ARQUIVOS)
        lista_arquivos = []

        for item_arquivo in arquivos:

            caminho_completo = os.path.join(
                DIRETORIO_ARQUIVOS, item_arquivo
            )

            # Verificando se o item é realmente um arquivo.
            if os.path.isfile(caminho_completo):

                with open(caminho_completo, "r", encoding="utf-8") as arquivo:
                    conteudo = arquivo.read()

                lista_arquivos.append({
                    "nome": item_arquivo,
                    "conteudo": conteudo
                })

        return jsonify({
            "status": "sucesso",
            "arquivos": lista_arquivos
        }), 200

    except Exception as e:
        return jsonify({
            "status": "erro",
            "mensagem": f"Erro ao listar os arquivos: {str(e)}"
        }), 500


# Alteração de arquivo já gerado ======================================
@arquivos_bp.put("/alterar-arquivo")
def alterar():
    try:
        dados = request.get_json()

        if not isinstance(dados, dict):
            return jsonify({
                "status": "erro",
                "mensagem": "Envie os dados no formato JSON!"
            }), 400

        nome_arquivo = dados.get("nome", "").strip()
        novo_conteudo = dados.get("conteudo", "").strip()

        if not validar_nome_arquivo(nome_arquivo) or novo_conteudo == "":
            return jsonify({
                "status": "erro",
                "mensagem": "Informar o NOME e o CONTEÚDO do arquivo!"
            }), 400

        caminho_completo = os.path.join(
            DIRETORIO_ARQUIVOS, nome_arquivo
        )

        if not verificar_arquivo(caminho_completo):
            return jsonify({
                "status": "erro",
                "mensagem": f"O arquivo '{nome_arquivo}' não foi encontrado!"
            }), 404

        with open(caminho_completo, "w", encoding="utf-8") as arquivo:
            arquivo.write(novo_conteudo)

        return jsonify({
            "status": "sucesso",
            "mensagem": f"Conteúdo do arquivo '{nome_arquivo}' alterado com sucesso!"
        }), 200

    except Exception as e:
        return jsonify({
            "status": "erro",
            "mensagem": f"Erro ao alterar o arquivo: {str(e)}"
        }), 500


# Exclusão de arquivo já gerado =======================================
@arquivos_bp.delete("/excluir-arquivo")
def excluir():
    try:
        dados = request.get_json()

        if not isinstance(dados, dict):
            return jsonify({
                "status": "erro",
                "mensagem": "Envie os dados no formato JSON!"
            }), 400

        nome_arquivo = dados.get("nome", "").strip()

        if not validar_nome_arquivo(nome_arquivo):
            return jsonify({
                "status": "erro",
                "mensagem": "Informar um NOME válido para exclusão!"
            }), 400

        caminho_completo = os.path.join(
            DIRETORIO_ARQUIVOS, nome_arquivo
        )

        if not verificar_arquivo(caminho_completo):
            return jsonify({
                "status": "erro",
                "mensagem": f"O arquivo '{nome_arquivo}' não foi encontrado!"
            }), 404

        if not os.path.isfile(caminho_completo):
            return jsonify({
                "status": "erro",
                "mensagem": "O caminho informado não corresponde a um arquivo!"
            }), 400

        # Remove fisicamente o arquivo.
        os.remove(caminho_completo)

        return jsonify({
            "status": "sucesso",
            "mensagem": f"Arquivo '{nome_arquivo}' excluído com sucesso!"
        }), 200

    except Exception as e:
        return jsonify({
            "status": "erro",
            "mensagem": f"Erro ao excluir o arquivo: {str(e)}"
        }), 500
