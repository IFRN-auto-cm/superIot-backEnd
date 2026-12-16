from flask import jsonify
from banco import conectar

def buscar_dispositivo(id_dispositivo):
    conexao = conectar()
    try:
        cursor = conexao.cursor(dictionary=True)
        try:
            sql = """
                SELECT id, numero_serie
                FROM dispositivo
                WHERE id = %s
            """
            cursor.execute(sql, (id_dispositivo,))
            return cursor.fetchone()
        finally:
            cursor.close()
    finally:
        conexao.close()

def adicionar_dispositivo(id_dispositivo):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        try:
            sql = """
                INSERT INTO dispositivo (nome, modelo_id, local_id, numero_serie, situacao,  id_cliente, cadastrado_em)
                VALUES (%s, %s, %s, %s, %s, %s, NOW())
            """
            cursor.execute(sql, ("leneddy",  1, 1, 'sn-004', 'sei nao', 'esp8266-004'))
            conexao.commit()
        except:
            print("Something else went wrong")
            return jsonify({'erro': 'Erro ao adicionar dispositivo'}), 500
        finally:
            cursor.close()
    finally:
        conexao.close()

    return jsonify({'funcionou': 'Deu certo'}), 201