from flask import Blueprint, jsonify

from services import dispositivos_service

dispositivos_bp = Blueprint('dispositivos', __name__)


@dispositivos_bp.route('/dispositivos', methods=['GET'])
def listar_dispositivos():
    return jsonify({'dados': dispositivos_service.listar_dispositivos()})


@dispositivos_bp.route('/teste', methods=['GET'])
def teste():
    return jsonify({'mensagem': 'API funcionando'}), 200


@dispositivos_bp.route('/sobre', methods=['GET'])
def sobre():
    return jsonify({
        'projeto': 'SuperIoT',
        'instituicao': 'IFRN',
        'campus': 'Ceará-Mirim',
        'versao': '1.0'
    }), 200