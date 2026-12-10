from repositories import dispositivos_repository

ESTADOS_VALIDOS = ['online', 'offline', 'desconhecido']


class ErroAPI(Exception):
    def __init__(self, mensagem, status):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def validar_payload(dados):
    if not isinstance(dados, dict):
        raise ErroAPI('JSON inválido ou não é um objeto', 400)

    id_cliente = dados.get('id_cliente')
    if not isinstance(id_cliente, str) or not id_cliente.strip():
        raise ErroAPI('Identificador inválido', 400)

    if dados.get('estado') not in ESTADOS_VALIDOS:
        raise ErroAPI('Estado inválido', 400)

    health = dados.get('health')
    if not isinstance(health, dict):
        raise ErroAPI('Health ausente ou inválido', 400)

    if type(health.get('RSSI')) is not int:
        raise ErroAPI('RSSI deve ser inteiro', 400)

    for campo in ['heap', 'stack', 'uptime']:
        valor = health.get(campo)
        if type(valor) is not int or valor < 0:
            raise ErroAPI(f'{campo} deve ser um inteiro não negativo', 400)


def processar_dados(dados):
    validar_payload(dados)

    dispositivo = dispositivos_repository.buscar_dispositivo_por_cliente(dados['id_cliente'])
    if dispositivo is None:
        raise ErroAPI('Dispositivo não cadastrado', 404)

    return dados


        # dispositivo[0] é o id encontrado na busca
        
    dispositivos_repository.salvar_estado_dispositivo(dispositivo[0], dados['estado'], dados['health'])