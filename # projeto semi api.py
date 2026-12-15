# testa a conexão com o banco
@app.route('/teste_conexao_banco', methods=['GET'])
def testar_banco():
    try:
        conexao = conectar()
        conexao.close()
    except Exception:
        return jsonify({'erro': 'Falha na conexão com o banco de dados'}), 500

    return jsonify({'mensagem': 'Conexão com o banco de dados bem-sucedida'}), 200


@app.route('/select', methods=['GET'])
def select_banco():
    # return "kauanny linda",200
    return jsonify({'dados': consultar('SELECT * FROM dispositivo')}), 200