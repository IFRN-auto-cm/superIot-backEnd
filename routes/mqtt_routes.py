from flask import Blueprint, jsonify, request

from services import mqtt_service
from services.mqtt_service import ErroAPI

mqtt_bp = Blueprint('mqtt', __name__)


@mqtt_bp.route('/interno/status_mqtt', methods=['POST'])
def status_mqtt():
    dados = request.get_json(silent=True)
    return jsonify({'mensagem': 'Status do MQTT recebido com sucesso', 'dados': dados}), 200


@mqtt_bp.route('/interno/dados_mqtt', methods=['POST'])
def receber_dados_mqtt():
    if not request.is_json:
        return jsonify({'erro': 'Content-Type deve ser application/json'}), 415

    dados = request.get_json(silent=True)

    try:
        mqtt_service.processar_dados(dados)
    except ErroAPI as e:
        return jsonify({'erro': e.mensagem}), e.status
    except Exception:
        return jsonify({'erro': 'Erro interno do servidor'}), 500

    return jsonify({'mensagem': 'Dados recebidos com sucesso', 'dados': dados}), 200


    