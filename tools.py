from orm import *
from datetime import date
from functions import *

def upload_file():

    storage_path = obter_storage()

    discos = listar_discos()

    if storage_path == None:
        return {
        "mensagem": "Selecione um disco",
        "acao": "selecionar_disco",
        "discos": discos
}

    return {
        "mensagem": "Envie o arquivo",
        "acao": "upload_arquivo"
    }

def configurar_disco(salvar: bool = False):
    
    if salvar:

        discos = listar_discos()

        return {
            "mensagem": "Selecione um disco",
            "acao": "selecionar_disco",
            "discos": discos
        }
    
    else:
        return {
            "acao": "remover_disco"
        }
    
def checar_disco():
    CONFIG_FILE = 'storage.json'

    with open(CONFIG_FILE, 'r') as file:

        dados = json.load(file)

        if dados.get('storage_path') != None:
            return {
                "mensagem": f"Sim! o armazenamento {dados.get('storage_path')} está cadastrado",
                "acao": "listagem"
            }
        
        else:
            return {
                "mensagem": "não há nenhum armazenamento cadastrado",
                "acao": "listagem"
            }

# ---------------------------------- COLOCAR ESSA FUNÇÃO --------------------------------------------------
def ultimos_arquivos_tool(limite: int = 10):

    arquivos = ultimos_arquivos(limite=limite)

    if arquivos:

        quantidade = len(arquivos)

        if quantidade > 1:

            return {
                "mensagem": f"esses são os {quantidade} últimos arquivos encontrados",
                "acao": "mostrar_arquivo",
                "arquivos": [
                    {
                        "nome": arquivo.nome,
                        "extensao": arquivo.extensao,
                        "tamanho": arquivo.tamanho,
                        "caminho": arquivo.caminho
                    }
                    for arquivo in arquivos
                ]
            }
        
        else:

            return {
                "mensagem": "esses são o último arquivo encontrado",
                "acao": "mostrar_arquivo",
                "arquivos": [
                    {
                        "nome": arquivo.nome,
                        "extensao": arquivo.extensao,
                        "tamanho": arquivo.tamanho,
                        "caminho": arquivo.caminho
                    }
                    for arquivo in arquivos
                ]
            }
    
    else:

        storage = obter_storage()

        if not storage:
            return {
                "mensagem": "nenhum arquivo encontrado, você ainda não tem um armazenamento cadastrado",
                "acao": "mostrar_arquivo",
            }
        
        else:
            return {
                "mensagem": "nenhum arquivo encontrado",
                "acao": "mostrar_arquivo"
            }

# ---------------------------------- COLOCAR ESSA FUNÇÃO --------------------------------------------------
def procurar_arquivo_tool(nome: str):
    
    arquivos = procurar_arquivo(nome=nome)

    if arquivos:

        quantidade = len(arquivos)

        if quantidade > 1:

            return {
                "mensagem": f"Esses são os {quantidade} arquivos encontrados",
                "acao": "mostrar_arquivo",
                "arquivos": [
                    {
                        "nome": arquivo.nome,
                        "extensao": arquivo.extensao,
                        "tamanho": arquivo.tamanho,
                        "caminho": arquivo.caminho
                    }
                    for arquivo in arquivos
                ]
            }
        
        else:

            return {
                "mensagem": "Esse foi o arquivo encontrado",
                "acao": "mostrar_arquivo",
                "arquivos": [
                    {
                        "nome": arquivo.nome,
                        "extensao": arquivo.extensao,
                        "tamanho": arquivo.tamanho,
                        "caminho": arquivo.caminho
                    }
                    for arquivo in arquivos
                ]
            }
    
    else:

        storage = obter_storage()

        if not storage:
            return {
                "mensagem": "Você ainda não tem um armazenamento cadastrado",
                "acao": "mostrar_arquivo",
            }
        
        else:
            return {
                "mensagem": "Nenhum arquivo encontrado",
                "acao": "mostrar_arquivo"
            }

# ---------------------------------- COLOCAR ESSA FUNÇÃO -------------------------------------------------- 
def arquivos_de_hoje_tool():

    arquivos = arquivos_de_hoje()

    if arquivos:

        quantidade = len(arquivos)

        if quantidade > 1:

            return {
                "mensagem": f"Esses são os {quantidade} arquivos encontrados de hoje {date.today()}",
                "acao": "mostrar_arquivo",
                "arquivos": [
                    {
                        "nome": arquivo.nome,
                        "extensao": arquivo.extensao,
                        "tamanho": arquivo.tamanho,
                        "caminho": arquivo.caminho
                    }
                    for arquivo in arquivos
                ]
            }
        
        else:

            return {
                "mensagem": f"Esse foi o arquivo encontrado de hoje {date.today()}",
                "acao": "mostrar_arquivo",
                "arquivos": [
                    {
                        "nome": arquivo.nome,
                        "extensao": arquivo.extensao,
                        "tamanho": arquivo.tamanho,
                        "caminho": arquivo.caminho
                    }
                    for arquivo in arquivos
                ]
            }
    
    else:

        storage = obter_storage()

        if not storage:
            return {
                "mensagem": "Você ainda não tem um armazenamento cadastrado",
                "acao": "mostrar_arquivo",
            }
        
        else:
            return {
                "mensagem": "Nenhum arquivo encontrado",
                "acao": "mostrar_arquivo"
            }