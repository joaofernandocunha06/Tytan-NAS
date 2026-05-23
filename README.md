# Tytan-NAS
NAS para sistema embarcado baseado em raspberry desenvolvido como projeto de faculdade 

Para rodar o projeto são necessários alguns requisitos.

Clone o repositório do projeto em seu dispositivo e crie um arquivo ".env" contendo a chave da API
 -- EXEMPLO --

 (Arquivo ".env") {
    GROQ_API_KEY= chave da API
 }

Se este projeto for implantado dentro de uma raspbery pi modelo zero 2w como o de nosso projeto,
poderá ser necessário a criação de um ambiente virtual de python para comportar as bibliotecas utilizadas
elas são:

- flask
- os
- json
- dotenv
- groq
- datetime
- psutil
- sqlalchemy

inicie o ambiente virtual de python (.venv) e instale as bibliotecas usando o comando:

pip3 install -r ./requirements

com o ambiente virtual ligado, basta rodar o arquivo "app.py" e o projeto já deverá estar funcionando

caso esteja testando em ambiente não embarcado como deskptop ou laptop, apenas instale as bibliotecas e rode o mesmo arquivo
