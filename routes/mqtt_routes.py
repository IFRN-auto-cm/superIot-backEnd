from flask import Blueprint, request, jsonify, current_app
from mysql.connector import Error, InterfaceError

from services import mqtt_service
from services.mqtt_service import ErroAPI

mqtt_bp = Blueprint('mqtt', __name__)


def receber(processar):
    try:
        request.is_json or mqtt_service.falhar('Content-Type deve ser application/json', 415)
        processar(request.get_json(silent=True))
    except ErroAPI as e:
        return jsonify({'erro': e.mensagem}), e.status
    except InterfaceError:
        current_app.logger.exception('Banco indisponível')
        return jsonify({'erro': 'Banco indisponível'}), 503
    except Error as e:
        current_app.logger.exception('Falha no banco')
        status = dict.fromkeys([2002, 2003, 2006, 2013, 2055], 503).get(e.errno, 500)
        return jsonify({'erro': 'Falha no banco'}), status

    return jsonify({'mensagem': 'Dados armazenados'}), 200


@mqtt_bp.route('/interno/dados_mqtt', methods=['POST'])
def dados_mqtt():
    return receber(mqtt_service.processar_metricas)


@mqtt_bp.route('/interno/status_mqtt', methods=['POST'])
def status_mqtt():
    return receber(mqtt_service.processar_status)