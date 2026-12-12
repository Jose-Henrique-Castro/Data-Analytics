from src.database import conectar

def incluir_aeroporto (codigo,nome,passageiros,capacidade,cidade):

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute( # Evitar SQL Injection
                """ 
                INSERT INTO tab_aeroportos (
                codigoaeroporto,
                nomeaeroporto,
                qtdpassageirosaeroporto,
                capacidadetrafegoaeroporto,
                cidadeaeroporto
                )
                VALUES (%s,%s,%s,%s,%s); 
                """,(codigo,nome,passageiros,capacidade,cidade)
            )


def consultar_aeroporto(codigo):

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute("""
                SELECT *
                FROM tab_aeroportos
                WHERE codigoaeroporto = %s
            """, (codigo,))

            resultado = cursor.fetchone()

            return resultado


def listar_aeroportos():

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute("""
                SELECT
                    a.codigoaeroporto,
                    a.nomeaeroporto,
                    a.qtdpassageirosaeroporto,
                    a.capacidadetrafegoaeroporto,
                    c.nomecidade

                FROM tab_aeroportos AS a

                INNER JOIN tab_cidades AS c
                    ON a.cidadeaeroporto = c.codigocidade

                ORDER BY a.codigoaeroporto
            """)

            resultado = cursor.fetchall()

            return resultado


def alterar_aeroporto(codigo, nome, passageiros, capacidade, cidade):

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute("""
                UPDATE tab_aeroportos

                SET
                    nomeaeroporto = %s,
                    qtdpassageirosaeroporto = %s,
                    capacidadetrafegoaeroporto = %s,
                    cidadeaeroporto = %s

                WHERE codigoaeroporto = %s
            """, (nome, passageiros, capacidade, cidade, codigo))

            return cursor.rowcount # informa quantas linhas foram afetadas pela operacao ( 0 nenhuma / 1 um aeroporto )


def excluir_aeroporto(codigo):

    with conectar() as conexao:
        with conexao.cursor() as cursor:

            cursor.execute("""
                DELETE FROM tab_aeroportos
                WHERE codigoaeroporto = %s
            """, (codigo,))

            return cursor.rowcount