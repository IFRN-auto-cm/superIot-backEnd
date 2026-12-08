
from banco import conectar

def buscar_dispositivo(id_cliente):
    conexao = conectar()
    try:
        cursor = conexao.cursor(dictionary=True)
        try:
            sql = """
                SELECT id, numero_serie
                FROM dispositivo
                WHERE numero_serie = %s
            """
            cursor.execute(sql, (id_cliente,))
            return cursor.fetchone()
        finally:
            cursor.close()
    finally:
        conexao.close()