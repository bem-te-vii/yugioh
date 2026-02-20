from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Caminho absoluto para evitar erros de diretório
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CARDS_DIR = os.path.join(BASE_DIR, 'static', 'cards')

@app.route('/cards/<path:filename>')
def get_card_image(filename):
    return send_from_directory(CARDS_DIR, filename)

@app.route('/duelar', methods=['POST'])
def duelar():
    data = request.json
    atacante = data['atacante']
    defensor = data['defensor']

    logica = ""
    dano = 0
    perdedor = None

    # Ajustado de 'modo' para 'posicao' para bater com o React
    if defensor['posicao'] == 'ataque':
        diferenca = atacante['atk'] - defensor['atk']
        
        if diferenca > 0:
            perdedor = "defensor"
            dano = diferenca
            logica = f"Sucesso! {atacante['nome']} destruiu {defensor['nome']} e causou {dano} de dano!"
        elif diferenca < 0:
            perdedor = "atacante"
            dano = abs(diferenca)
            logica = f"Falha! {defensor['nome']} era mais forte. Você perdeu {dano} de vida!"
        else:
            perdedor = "ambos"
            logica = "Empate! Ambas as cartas foram destruídas!"
    
    return jsonify({
        "mensagem": logica,
        "dano_lp": dano,
        "perdedor": perdedor
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)