from banco import conectar


# Procura o dispositivo no banco pelo id_cliente
def buscar_dispositivo_por_cliente(id_cliente):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('SELECT id FROM dispositivo WHERE id_cliente = %s', (id_cliente,))
    dispositivo = cursor.fetchone()  # None se não encontrar
    cursor.close()
    conexao.close()
    return dispositivo


    # Salva o estado atual do dispositivo (insere ou atualiza)
def salvar_estado_dispositivo(dispositivo_id, estado, health):
    conexao = conectar()
    cursor = conexao.cursor()
    sql = '''
        INSERT INTO estado_dispositivo
            (dispositivo_id, estado, rssi, heap, stack, uptime, ultimo_contato_em, atualizado_em)
        VALUES (%s, %s, %s, %s, %s, %s, NOW(), NOW())
        ON DUPLICATE KEY UPDATE
            estado = VALUES(estado), rssi = VALUES(rssi), heap = VALUES(heap),
            stack = VALUES(stack), uptime = VALUES(uptime),
            ultimo_contato_em = NOW(), atualizado_em = NOW()
    '''
    try:
        cursor.execute(sql, (dispositivo_id, estado, health['RSSI'], health['heap'],
                             health['stack'], health['uptime']))
        conexao.commit()    # confirma a gravação
    except Exception:
        conexao.rollback()  # desfaz se der erro
        raise
    finally:
        cursor.close()
        conexao.close()