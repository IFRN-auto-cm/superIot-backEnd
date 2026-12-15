from banco import conectar
from repositorio import buscar_dispositivo, adicionar_dispositivo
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






   # Procura o dispositivo no banco pelo id_cliente
def buscar_dispositivo_por_cliente(id_cliente):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('SELECT id FROM dispositivo WHERE id_cliente = %s', (id_cliente,))
    dispositivo = cursor.fetchone()  # None se não encontrar
    cursor.close()
    conexao.close()
    return dispositivo


# Recebe o status do serviço MQTT
@app.route('/interno/status_mqtt', methods=['POST'])
def status_mqtt():
    dados = request.get_json(silent=True)
    return jsonify({'mensagem': 'Status do MQTT recebido com sucesso', 'dados': dados}), 200

# Recebe os dados enviados pelo serviço MQTT
@app.route('/interno/dados_mqtt', methods=['POST'])
def receber_dados_mqtt():

    # Verifica se o conteúdo é JSON
    if not request.is_json:
        return jsonify({'erro': 'Content-Type deve ser application/json'}), 415

    # Lê o JSON e verifica se é um objeto
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({'erro': 'JSON inválido ou não é um objeto'}), 400

    # Valida o identificador
    id_cliente = dados.get('id_cliente')
    if not isinstance(id_cliente, str) or not id_cliente.strip():
        return jsonify({'erro': 'Identificador inválido'}), 400

    # Valida o estado
    estado = dados.get('estado')
    if estado not in ESTADOS_VALIDOS:
        return jsonify({'erro': 'Estado inválido'}), 400

    # Valida o health
    health = dados.get('health')
    if not isinstance(health, dict):
        return jsonify({'erro': 'Health ausente ou inválido'}), 400

    # Valida o RSSI
    if type(health.get('RSSI')) is not int:
        return jsonify({'erro': 'RSSI deve ser inteiro'}), 400

    # Valida heap, stack e uptime
    for campo in ['heap', 'stack', 'uptime']:
        valor = health.get(campo)
        if type(valor) is not int or valor < 0:
            return jsonify({'erro': f'{campo} deve ser um inteiro não negativo'}), 400

    # Verifica se o dispositivo está cadastrado
    if buscar_dispositivo_por_cliente(id_cliente) is None:
        return jsonify({'erro': 'Dispositivo não cadastrado'}), 404

    return jsonify({'mensagem': 'Dados recebidos com sucesso', 'dados': dados}), 200

@app.route('/select/<int:device_id>', methods=['GET'])
def select_banco(device_id):
    dispositivo = buscar_dispositivo(device_id)
    return jsonify({'dados': dispositivo}), 200


@app.route('/select/<int:device_id>', methods=['GET'])
def select_banco(device_id):
    dispositivo = buscar_dispositivo(device_id)
    return jsonify({'dados': dispositivo}), 200
    # return "kauanny linda",200
    #return jsonify({'dados': consultar('SELECT * FROM dispositivo')}), 200


@app.route('/select/<int:device_id>', methods=['GET'])
def select_banco(device_id):
    dispositivo = buscar_dispositivo(device_id)
    return jsonify({'dados': dispositivo}), 200

@app.route('/adicionar_dispositivo', methods=['POST'])
def adicionar_dispositivo_endpoint():
    # dados = request.get_json(silent=True)
    # id_dispositivo = dados.get('id_dispositivo')
    # if not id_dispositivo:
    #     return jsonify({'erro': 'Identificador do dispositivo é obrigatório'}), 400
    adicionar_dispositivo(0)
    return jsonify({'mensagem': 'Dispositivo adicionado com sucesso'}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)





