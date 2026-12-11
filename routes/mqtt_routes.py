from flask import Blueprint, request, jsonify, current_app

from services import mqtt_service
from services.mqtt_service import ErroAPI

mqtt_bp = Blueprint('mqtt', __name__)


def receber(processar):
    try:
        request.is_json or mqtt_service.falhar('Content-Type deve ser application/json', 415)
        processar(request.get_json(silent=True))
    except ErroAPI as e:
        return jsonify({'erro': e.mensagem}), e.status
    except Exception:
        current_app.logger.exception('Falha ao gravar')
        return jsonify({'erro': 'Erro interno do servidor'}), 500

    return jsonify({'mensagem': 'Dados armazenados'}), 200


@mqtt_bp.route('/interno/dados_mqtt', methods=['POST'])
def dados_mqtt():
    return receber(mqtt_service.processar_metricas)


@mqtt_bp.route('/interno/status_mqtt', methods=['POST'])
def status_mqtt():
    return receber(mqtt_service.processar_status)