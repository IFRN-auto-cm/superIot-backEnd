from repositories import dispositivos_repository

PROBLEMAS = [
    {"descricao": "Nenhum problema identificado", "gravidade": 0},
    {"descricao": "Sinal Wi-Fi fraco", "gravidade": 1},
    {"descricao": "Comunicação instável", "gravidade": 2},
    {"descricao": "Dispositivo sem comunicação", "gravidade": 3},
]


def listar_dispositivos():
    dados = []

    # agora os dispositivos vêm do banco
    for id, nome, localizacao, status, ultima_comunicacao, rssi in dispositivos_repository.listar_dispositivos():
        if status == 'online':
            problema = PROBLEMAS[0]
        elif status == 'offline':
            problema = PROBLEMAS[3]
        else:
            problema = {"descricao": "Estado do dispositivo desconhecido", "gravidade": 2}

        dados.append({
            'id': id,
            'status': status,
            'dispositivo': {
                'nome': nome,
                'localizacao': localizacao,
            },
            'ultima_comunicacao': ultima_comunicacao,
            'rssi': rssi,
            'problema': problema,
        })

    return dados