from flask import Flask, render_template, jsonify
from data import *

app = Flask(__name__)

# ROTA 1: A Home Page (Visual)
@app.route('/')
def home():
    return render_template('index.html')

# ROTA 2: A API (Dados)
@app.route('/api/alunos')
def api_alunos():
    return jsonify(alunos)

if __name__ == '__main__':
    app.run(debug=True)