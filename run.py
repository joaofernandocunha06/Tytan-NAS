import os
import json
from tools import *
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

tools = [
    {
        "type": "function",
        "function": {
            "name": "DEFINIR NOME DA FUNÇÃO",
            "description": "DEFINIR DESCRIÇÃO",
            "parameters": {
                "type": "object",
                "properties": {
                    "PARÂMETROS": {
                        "type": "TIPAGEM",
                        "description": "DESCRIÇÃO DO PARÂMETRO"
                    }
                },
                "required": ["PARÂMETROS"]
            }
        }
    },
]

def perguntar(pergunta: str):
    response = client.chat.completions.create(
        # model="gpt-4o-mini",
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Você é um assistente que gerencia o armazenamento de dados usando funções predefinidas"},
            {"role": "user", "content": pergunta}
        ],
        tools=tools,
        tool_choice="auto",
        temperature=0
)

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        print(f"Tool chamada: {tool_name}")
        print(f"Argumentos: {args}")

        if tool_name == "NOME DA FUNÇÃO":
            pass
            #return consultar_status_pedido(**args)

    return message.content