# gerenciamento da conexao com o banco

import os # Acessar recursos do Sistema Operacional
import psycopg # Importar Driver de comunicacao PostgreSQL

from dotenv import load_dotenv # biblioteca para carregar variaveis de ambiente

load_dotenv() # Carregar variaveis do ambiente python
# () chama e executa a funcao , sem isso seria apenas uma referencia

def conectar(): # criar funcao para evitar duplicacao
    
    conexao = psycopg.connect( # estabelecer sessao com banco de dados
                                    # chama a funcao environ que recebe a chave "DB_HOST" e retorna seu valor no argumento host
        host=os.environ["DB_HOST"], # host = onde o PostgreSQL esta executando 
        port=os.environ["DB_PORT"], # port = porta de comunicacao com o PostgreSQL
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]

    ) # conexao e um objeto de conexao , dentro possuem os argumentos para chamar a funcao. 
      # por exemplo soma(10,20) no qual chama a funcao no escopo global , mas nesse caso a funcao esta dentro da biblioteca psycopg

    return conexao # retorna um objeto connection com seus atributos e metodos