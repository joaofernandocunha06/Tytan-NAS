from flask import Flask, render_template, jsonify, request
from run import perguntar

app = Flask(__name__)

# ROTA 1: A Home Page (Visual)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/perguntar')
def consulta_ia():
    pergunta = request.args.get('q')
    return jsonify({
        "pergunta": perguntar(pergunta)
    })

if __name__ == '__main__':
    app.run(debug=True)