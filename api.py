from flask import Flask, jsonify
from flask_cors import CORS

from banco import conectar
from routes.mqtt_routes import mqtt_bp
from routes.dispositivos_routes import dispositivos_bp

app = Flask(__name__)
CORS(app)  # libera o acesso do frontend

# registra as rotas que estão separadas
app.register_blueprint(mqtt_bp)
app.register_blueprint(dispositivos_bp)


# executa um SELECT e devolve uma lista que pode virar JSON
def consultar(sql):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(sql)
        colunas = [coluna[0] for coluna in cursor.description]  # nomes das colunas
        dados = [dict(zip(colunas, linha)) for linha in cursor.fetchall()]
        cursor.close()
        return dados
    finally:
        conexao.close()


# consulta os dispositivos
@app.route('/dispositivos', methods=['GET'])
def listar_dispositivos():
    return jsonify({'dados': consultar('SELECT * FROM dispositivo')}), 200


# consulta todas as tabelas do banco
@app.route('/tabelas', methods=['GET'])
def listar_tabelas():
    tabelas = {}

    for linha in consultar('SHOW TABLES'):
        nome = list(linha.values())[0]
        tabelas[nome] = consultar(f'SELECT * FROM `{nome}`')  # o nome vem do próprio banco

    return jsonify({'dados': tabelas}), 200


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


# testa a conexão com o banco
@app.route('/teste/conexao_banco', methods=['GET'])
def testar_banco():
    try:
        conexao = conectar()
        conexao.close()
    except Exception:
        return jsonify({'erro': 'Falha na conexão com o banco de dados'}), 500

    return jsonify({'mensagem': 'Conexão com o banco de dados bem-sucedida'}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)