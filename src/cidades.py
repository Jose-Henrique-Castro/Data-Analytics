from src.database import conectar


def listar_cidades(): # para o usuario selecionar uma cidade pela interface grafica 

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute("""
                SELECT codigocidade, nomecidade
                FROM tab_cidades
                ORDER BY nomecidade
            """)

            return cursor.fetchall()