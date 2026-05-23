import json
import os
from tools import *
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

tools = [

    {
        "type": "function",
        "function": {
            "name": "upload_file",
            "description": "devolve um campo para o usuário fazer upload de um arquivo para o sistema",
            "parameters": {
                "type": "object",
                "properties": {}
            },
            "required": []
        },
    },

    {
        "type": "function",
        "function": {
            "name": "configurar_disco",
            "description": "função que configura/salva o caminho do armazenamento se recebe um valor ou remove se não receber nada",
            "parameters": {
                "type": "object",
                "properties": {
                    "salvar": {
                        "type": "boolean",
                        "description": "define se salva um armazenamento novo ou remove"
                    }
                },
            },
            "required": []
        },
    },

    {
        "type": "function",
        "function": {
            "name": "checar_disco",
            "description": "função que checa se há algum armazenamento cadastrado. Caso não houver, informa",
            "parameters": {
                "type": "object",
                "properties": {}
            },
            "required": []
        },
    },

    {
        "type": "function",
        "function": {
            "name": "ultimos_arquivos_tool",
            "description": "mostra os arquivos cadastrados mais recentes",
            "parameters": {
                "type": "object",
                "properties": {
                    "limite": {
                        "type": "integer",
                        "description": "numero variável de 0 a 10 responsável por buscar os últimos arquivos. Não precisa ser informado para a execução"
                    }
                },
            },
            "required": []
        },
    },

    {
        "type": "function",
        "function": {
            "name": "procurar_arquivo_tool",
            "description": "mostra os arquivos cadastrados buscando pelo nome",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome": {
                        "type": "string",
                        "description": "valor usado para buscar coisas exatas ou aproximadas do valor real"
                    }
                },
                "required": ["nome"]
            }
        },
    },

    {
        "type": "function",
        "function": {
            "name": "arquivos_de_hoje_tool",
            "description": "mostra os arquivos cadastrados do dia atual",
            "parameters": {
                "type": "object",
                "properties": {}
            },
            "required": []
        },
    },

]

def perguntar(pergunta: str):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Você é um NAS chamado Tytan e gerencia o armazenamento pessoal através de perguntas e respostas humanas"
            },
            {
                "role": "user",
                "content": pergunta
            }
        ],
        tools=tools,
        tool_choice="auto",
        temperature=1
    )

    message = response.choices[0].message

    if message.tool_calls:

        tool_call = message.tool_calls[0]

        tool_name = tool_call.function.name

        args = json.loads(tool_call.function.arguments)

        if tool_name == "upload_file":
            return upload_file()
        
        if tool_name == "configurar_disco":
            return configurar_disco(**args)
        
        if tool_name == "checar_disco":
            return checar_disco()
        
        if tool_name == "ultimos_arquivos_tool":
            return ultimos_arquivos_tool(**args)

        if tool_name == "procurar_arquivo_tool":
            return procurar_arquivo_tool(**args)
        
        if tool_name == "arquivos_de_hoje_tool":
            return arquivos_de_hoje_tool()

    return {
        "mensagem": message.content
    }