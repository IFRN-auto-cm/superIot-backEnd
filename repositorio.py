from banco import conectar


def buscar_dispositivo(id_cliente):
    conexao = conectar()
    try:
        cursor = conexao.cursor(dictionary=True)
        try:
            sql = """
                SELECT id, id_cliente
                FROM dispositivo
                WHERE id_cliente = %s
            """
            cursor.execute(sql, (id_cliente,))
            return cursor.fetchone()
        finally:
            cursor.close()
    finally:
        conexao.close()