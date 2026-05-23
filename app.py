from flask import Flask, render_template, jsonify, request
from orm import *
from config import perguntar
from functions import salvar_storage, obter_storage
import os

app = Flask(__name__)

# ROTA 1: A Home Page (Visual)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/perguntar')
def rota_perguntar():

    pergunta = request.args.get('q')

    resposta = perguntar(pergunta)

    return jsonify(resposta)

@app.route('/upload', methods=['POST'])
def upload_file():

    arquivo = request.files.get('arquivo')

    if not arquivo:

        return jsonify({
            'erro': 'Nenhum arquivo enviado',
            'mensagem': ''
        }), 400

    storage_path = obter_storage()

    if storage_path is not None:
        pasta_tytan = os.path.join(
            storage_path,
            'TytanNAS'
        )

        if os.path.exists(storage_path) != True:
            return jsonify({
                'erro': 'Dispositivo de armazenamento desconectado ou corrompido',
                'mensagem': ''
            }), 400

    else:
        return jsonify({
            'erro': 'Nenhum armazenamento configurado',
            'mensagem': ''
        }), 400
        
    os.path.join(
        pasta_tytan, 
        arquivo.filename
    )

    os.makedirs(pasta_tytan, exist_ok=True)

    caminho_arquivo = os.path.join(
        pasta_tytan,
        arquivo.filename
    )

    arquivo.save(caminho_arquivo)
    
    registrar_arquivo(
        nome=arquivo.filename,
        caminho=caminho_arquivo,
        extensao=os.path.splitext(
            arquivo.filename
        )[1],
        tamanho=os.path.getsize(caminho_arquivo)
    )

    return jsonify({
        'erro': '',
        'mensagem': 'Arquivo enviado com sucesso',
        'arquivo': arquivo.filename
    })

@app.route('/configurar_storage', methods=['POST'])
def configurar_storage_route():

    dados = request.get_json()

    path = dados.get('path')

    salvar_storage(path)

    return jsonify({
        'mensagem': f'Disco configurado: {path}'
    })

@app.route('/remover_disco')
def remover_disco():
    salvar_storage()

    return jsonify({
        'mensagem': 'disco removido'
    })

if __name__ == '__main__':
    db_init()
    app.run(host='0.0.0.0', port=5000, debug=True)