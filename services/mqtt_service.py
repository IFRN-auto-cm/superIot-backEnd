from repositories import dispositivos_repository

ESTADOS_VALIDOS = ['online', 'offline', 'desconhecido']


class ErroAPI(Exception):
    def __init__(self, mensagem, status):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


# "condição or falhar(...)": só chama falhar quando a condição é falsa
def falhar(mensagem, status=400):
    raise ErroAPI(mensagem, status)


def validar_cliente(dados):
    isinstance(dados, dict) or falhar('JSON inválido')
    id_cliente = dados.get('id_cliente')
    (isinstance(id_cliente, str) and id_cliente.strip()) or falhar('Identificador inválido')


def buscar_id(id_cliente):
    dispositivo = dispositivos_repository.buscar_dispositivo_por_cliente(id_cliente)
    dispositivo or falhar('Dispositivo não cadastrado', 404)
    return dispositivo[0]


def processar_metricas(dados):
    validar_cliente(dados)

    health = dados.get('health')
    isinstance(health, dict) or falhar('Health ausente ou inválido')
    type(health.get('RSSI')) is int or falhar('RSSI deve ser inteiro')

    for campo in ['heap', 'stack', 'uptime']:
        valor = health.get(campo)
        (type(valor) is int and valor >= 0) or falhar(f'{campo} deve ser um inteiro não negativo')

    dispositivos_repository.salvar_metricas(buscar_id(dados['id_cliente']), health)


def processar_status(dados):
    validar_cliente(dados)

    estado = dados.get('estado')
    estado in ESTADOS_VALIDOS or falhar('Estado inválido')

    dispositivos_repository.salvar_status(buscar_id(dados['id_cliente']), estado)