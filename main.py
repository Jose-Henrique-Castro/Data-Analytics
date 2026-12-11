# programa principal

from database import conectar

with conectar() as conexao: # conexao recebe o valor de conectar() objeto com seus atributos e classes
    print("Connection succeed!") # nao precisa fechar , tudo usado no bloco de codigo

    with conexao.cursor() as cursor:
        cursor.execute("SELECT current_database();")

        resultado = cursor.fetchone()

        print(resultado)
