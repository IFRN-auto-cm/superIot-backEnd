from banco import conectar
import random
from datetime import datetime, timedelta

from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DISPOSITIVOS = [
    {"id": 1, "nome": "Sensor de Temperatura", "localizacao": "Laboratório de Robótica"},
    {"id": 2, "nome": "Controle de Ar-Condicionado", "localizacao": "Sala A-12"},
    {"id": 3, "nome": "Sensor de Umidade", "localizacao": "Biblioteca"},
    {"id": 4, "nome": "Controle de Acesso", "localizacao": "Entrada Principal"},
    {"id": 5, "nome": "Sensor de Nível", "localizacao": "Reservatório de Água"},
]

PROBLEMAS = [
    {"descricao": "Nenhum problema identificado", "gravidade": 0},
    {"descricao": "Sinal Wi-Fi fraco", "gravidade": 1},
    {"descricao": "Comunicação instável", "gravidade": 2},
    {"descricao": "Dispositivo sem comunicação", "gravidade": 3},
]

ESTADOS_VALIDOS = ['online', 'offline', 'desconhecido']


@app.route('/dispositivos', methods=['GET'])
def listar_dispositivos():
    dados = []

    for dispositivo in DISPOSITIVOS:
        status = random.choice(ESTADOS_VALIDOS)
        ultima_comunicacao = datetime.now() - timedelta(minutes=random.randint(0, 180))
        rssi = random.randint(-95, -35) if status == 'online' else None

        if status == 'online':
            problema = random.choice(PROBLEMAS[:3])
        elif status == 'offline':
            problema = PROBLEMAS[3]
        else:
            problema = {"descricao": "Estado do dispositivo desconhecido", "gravidade": 2}

        dados.append({
            'id': dispositivo['id'],
            'status': status,
            'dispositivo': {
                'nome': dispositivo['nome'],
                'localizacao': dispositivo['localizacao'],
            },
            'ultima_comunicacao': ultima_comunicacao.isoformat(timespec='seconds'),
            'rssi': rssi,
            'problema': problema,
        })

    return jsonify({'dados': dados})


@app.route('/teste', methods=['GET'])
def teste():
    return jsonify({'mensagem': 'API funcionando'}), 200


@app.route('/sobre', methods=['GET'])
def sobre():
    return jsonify({
        'projeto': 'SuperIoT',
        'instituicao': 'IFRN',
        'campus': 'Ceará-Mirim',
        'versao': '1.0'
    }), 200


@app.route('/interno/dados_mqtt', methods=['POST'])
def receber_dados_mqtt():

    if not request.is_json:
        return jsonify({'erro': 'Content-Type deve ser application/json'}), 415

    dados = request.get_json(silent=True)
    # if not isinstance(dados, dict):
    #     return jsonify({'erro': 'JSON inválido ou não é um objeto'}), 400

    # id_cliente = dados.get('id_cliente')
    # if not isinstance(id_cliente, str) or not id_cliente.strip():
    #     return jsonify({'erro': 'Identificador inválido'}), 400

    # estado = dados.get('estado')
    # if estado not in ESTADOS_VALIDOS:
    #     return jsonify({'erro': 'Estado inválido'}), 400

    # health = dados.get('health')
    # if not isinstance(health, dict):
    #     return jsonify({'erro': 'Health ausente ou inválido'}), 400

    # if type(health.get('RSSI')) is not int:
    #     return jsonify({'erro': 'RSSI deve ser inteiro'}), 400

    # for campo in ['heap', 'stack', 'uptime']:
    #     valor = health.get(campo)
    #     if type(valor) is not int or valor < 0:
    #         return jsonify({'erro': f'{campo} deve ser um inteiro não negativo'}), 400

    # print(f'Recebido: {id_cliente} | {estado} | {health}', flush=True)

    return jsonify({'mensagem': 'Dados recebidos com sucesso', 'dados': dados}), 200


@app.route("/interno/status_mqtt", methods=["POST"])
def status_mqtt():
    dados = request.get_json(silent=True)

    return jsonify({
        "mensagem": "Status do MQTT recebido com sucesso",
        "dados": dados
    }), 200

  
@app.route("/teste/conexao_banco", methods=["GET"])    
def conexao_banco():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('SELECT DATABASE()')
    dados = cursor.fetchone()
    print(dados)
    cursor.close()
    conexao.close()

    return jsonify({
        "mensagem": "Status do MQTT recebido com sucesso",
        "dados": {"dados": dados}
    }), 200








if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)




    