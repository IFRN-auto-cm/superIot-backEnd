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

        # Executa um INSERT ou UPDATE
def executar_gravacao(sql, parametros):
    conexao = conectar()
    cursor = conexao.cursor()
    try:
        cursor.execute(sql, parametros)
        conexao.commit()
    except Exception:
        conexao.rollback()
        raise
    finally:
        cursor.close()
        conexao.close()


# Grava só as métricas
def salvar_metricas(dispositivo_id, health):
    sql = '''
        INSERT INTO estado_dispositivo
            (dispositivo_id, estado, rssi, heap, stack, uptime,
             ultimo_contato_em, atualizado_em, metricas_recebidas_em)
        VALUES (%s, 'desconhecido', %s, %s, %s, %s,
                UTC_TIMESTAMP(), UTC_TIMESTAMP(), UTC_TIMESTAMP())
        ON DUPLICATE KEY UPDATE
            rssi = VALUES(rssi), heap = VALUES(heap),
            stack = VALUES(stack), uptime = VALUES(uptime),
            ultimo_contato_em = UTC_TIMESTAMP(), atualizado_em = UTC_TIMESTAMP(),
            metricas_recebidas_em = UTC_TIMESTAMP()
    '''
    executar_gravacao(sql, (dispositivo_id, health['RSSI'], health['heap'],
                            health['stack'], health['uptime']))


# Grava só o estado
def salvar_status(dispositivo_id, estado):
    sql = '''
        INSERT INTO estado_dispositivo
            (dispositivo_id, estado, ultimo_contato_em, atualizado_em, status_recebido_em)
        VALUES (%s, %s, UTC_TIMESTAMP(), UTC_TIMESTAMP(), UTC_TIMESTAMP())
        ON DUPLICATE KEY UPDATE
            estado = VALUES(estado),
            ultimo_contato_em = UTC_TIMESTAMP(), atualizado_em = UTC_TIMESTAMP(),
            status_recebido_em = UTC_TIMESTAMP()
    '''
    executar_gravacao(sql, (dispositivo_id, estado))


# Consulta os dispositivos para o frontend
def listar_dispositivos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute('''
        SELECT d.id, d.nome, l.nome,
               COALESCE(e.estado, 'desconhecido'),
               DATE_FORMAT(e.ultimo_contato_em, '%Y-%m-%dT%H:%i:%s'),
               e.rssi
        FROM dispositivo AS d
        LEFT JOIN `local` AS l ON l.id = d.local_id
        LEFT JOIN estado_dispositivo AS e ON e.dispositivo_id = d.id
        ORDER BY d.id
    ''')
    linhas = cursor.fetchall()
    cursor.close()
    conexao.close()
    return linhas