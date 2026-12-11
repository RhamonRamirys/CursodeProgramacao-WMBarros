
# Comunica com o Docker onde está a imagem do Projeto Flask em Python.
FROM python:3.12-slim

# Diretório de trabalho dentro do Container.
WORKDIR /app

# Instala as bibliotecas necessárias para executar o projeto.
RUN pip install --no-cache-dir "Flask>=3,<4" Flask-Cors requests

# Copia os arquivos locais para dentro do Container.
COPY . .

# Porta de comunicação do projeto.
EXPOSE 5003