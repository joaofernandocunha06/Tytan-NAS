import json
import psutil

CONFIG_FILE = 'storage.json'

def salvar_storage(path: str = None):

    with open(CONFIG_FILE, 'w') as file:

        json.dump({
            'storage_path': path
        }, file)

def obter_storage():

    with open(CONFIG_FILE, 'r') as file:

        dados = json.load(file)

    return dados.get('storage_path')

def listar_discos():

    discos = []

    particoes = psutil.disk_partitions()

    for particao in particoes:

        caminho = particao.mountpoint

        try:

            uso = psutil.disk_usage(caminho)

            livre_gb = round(uso.free / (1024 ** 3), 2)

            total_gb = round(uso.total / (1024 ** 3), 2)

            discos.append({
                'nome': particao.device,
                'path': caminho,
                'livre': f'{livre_gb} GB livres',
                'total': f'{total_gb} GB total'
            })

        except PermissionError:

            continue

    return discos