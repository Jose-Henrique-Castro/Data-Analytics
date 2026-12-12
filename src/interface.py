import tkinter as tk
from tkinter import ttk, messagebox

import psycopg

from src.aeroportos import (
    incluir_aeroporto,
    consultar_aeroporto,
    listar_aeroportos,
    alterar_aeroporto,
    excluir_aeroporto
)

from src.cidades import listar_cidades
from src.validacoes import validar_aeroporto


def iniciar_interface():

    # Configuração da janela

    janela = tk.Tk()
    janela.title("Sistema de Aeroportos")
    janela.geometry("1000x650")
    janela.minsize(900, 600)

    cidades = []

    titulo = tk.Label(
        janela,
        text="Sistema de Gerenciamento de Aeroportos",
        font=("Arial", 20, "bold")
    )

    titulo.pack(pady=20)

    formulario = tk.Frame(janela)
    formulario.pack(pady=10)

    # Campo de código

    tk.Label(formulario, text="Código:").grid(
        row=0, column=0, sticky="w"
    )

    entrada_codigo = tk.Entry(formulario, width=40)
    entrada_codigo.grid(row=0, column=1, pady=5)

    # Campo de nome

    tk.Label(formulario, text="Nome:").grid(
        row=1, column=0, sticky="w"
    )

    entrada_nome = tk.Entry(formulario, width=40)
    entrada_nome.grid(row=1, column=1, pady=5)

    # Campo de passageiros

    tk.Label(formulario, text="Passageiros:").grid(
        row=2, column=0, sticky="w"
    )

    entrada_passageiros = tk.Entry(formulario, width=40)
    entrada_passageiros.grid(row=2, column=1, pady=5)

    # Campo de capacidade

    tk.Label(formulario, text="Capacidade:").grid(
        row=3, column=0, sticky="w"
    )

    entrada_capacidade = tk.Entry(formulario, width=40)
    entrada_capacidade.grid(row=3, column=1, pady=5)

    # Campo de cidade

    tk.Label(formulario, text="Cidade:").grid(
        row=4, column=0, sticky="w"
    )

    entrada_cidade = ttk.Combobox(
        formulario,
        state="readonly",
        width=37
    )

    entrada_cidade.grid(row=4, column=1, pady=5)

    # Tabela de aeroportos

    colunas = (
        "codigo",
        "nome",
        "passageiros",
        "capacidade",
        "cidade"
    )

    tabela = ttk.Treeview(
        janela,
        columns=colunas,
        show="headings",
        height=8
    )

    tabela.heading("codigo", text="Código")
    tabela.heading("nome", text="Nome")
    tabela.heading("passageiros", text="Passageiros")
    tabela.heading("capacidade", text="Capacidade")
    tabela.heading("cidade", text="Cidade")

    tabela.column("codigo", width=80)
    tabela.column("nome", width=280)
    tabela.column("passageiros", width=120)
    tabela.column("capacidade", width=120)
    tabela.column("cidade", width=180)

    # Carregar cidades do PostgreSQL

    def carregar_cidades():

        try:

            cidades[:] = listar_cidades()

            opcoes = [
                f"{codigo} - {nome}"
                for codigo, nome in cidades
            ]

            entrada_cidade["values"] = opcoes

        except psycopg.Error as erro:

            messagebox.showerror(
                "Erro",
                f"Não foi possível carregar as cidades.\n{erro}"
            )

    # Limpar o formulário

    def limpar_campos():

        entrada_codigo.delete(0, tk.END)
        entrada_nome.delete(0, tk.END)
        entrada_passageiros.delete(0, tk.END)
        entrada_capacidade.delete(0, tk.END)
        entrada_cidade.set("")

    # Recuperar e validar os dados do formulário

    def obter_dados():

        codigo = entrada_codigo.get()
        nome = entrada_nome.get()
        passageiros = entrada_passageiros.get()
        capacidade = entrada_capacidade.get()

        indice = entrada_cidade.current()

        if indice == -1:
            raise ValueError("Selecione uma cidade.")

        cidade = cidades[indice][0]

        return validar_aeroporto(
            codigo,
            nome,
            passageiros,
            capacidade,
            cidade
        )

    # Atualizar a tabela gráfica

    def atualizar_tabela():

        try:

            aeroportos = listar_aeroportos()

            for item in tabela.get_children():
                tabela.delete(item)

            for aeroporto in aeroportos:

                tabela.insert(
                    "",
                    tk.END,
                    values=aeroporto
                )

        except psycopg.Error as erro:

            messagebox.showerror(
                "Erro",
                f"Não foi possível consultar os aeroportos.\n{erro}"
            )

    # Tratamento de exceções

    def tratar_erro(erro):

        if isinstance(erro, ValueError):

            messagebox.showerror(
                "Dados inválidos",
                str(erro)
            )

        elif isinstance(erro, psycopg.errors.UniqueViolation):

            messagebox.showerror(
                "Registro duplicado",
                "Já existe um aeroporto com esse código ou nome."
            )

        elif isinstance(erro, psycopg.errors.ForeignKeyViolation):

            messagebox.showerror(
                "Integridade referencial",
                "A operação viola uma relação entre tabelas."
            )

        elif isinstance(erro, psycopg.OperationalError):

            messagebox.showerror(
                "Erro de conexão",
                "Não foi possível acessar o PostgreSQL."
            )

        else:

            messagebox.showerror(
                "Erro",
                f"Não foi possível realizar a operação.\n{erro}"
            )

    # CREATE - Inclusão

    def acao_incluir():

        try:

            dados = obter_dados()

            confirmacao = messagebox.askyesno(
                "Confirmação",
                "Deseja cadastrar este aeroporto?"
            )

            if not confirmacao:
                return

            incluir_aeroporto(*dados)

            messagebox.showinfo(
                "Sucesso",
                "Aeroporto cadastrado com sucesso!"
            )

            limpar_campos()
            atualizar_tabela()

        except (ValueError, psycopg.Error) as erro:

            tratar_erro(erro)

    # READ - Consulta

    def acao_consultar():

        codigo = entrada_codigo.get().strip().upper()

        if not codigo:

            messagebox.showwarning(
                "Aviso",
                "Informe o código do aeroporto."
            )

            return

        try:

            aeroporto = consultar_aeroporto(codigo)

            if aeroporto is None:

                messagebox.showinfo(
                    "Consulta",
                    "Aeroporto não encontrado."
                )

                return

            limpar_campos()

            entrada_codigo.insert(0, aeroporto[0])
            entrada_nome.insert(0, aeroporto[1])
            entrada_passageiros.insert(0, str(aeroporto[2]))
            entrada_capacidade.insert(0, str(aeroporto[3]))

            for indice, cidade in enumerate(cidades):

                if cidade[0] == aeroporto[4]:

                    entrada_cidade.current(indice)
                    break

        except psycopg.Error as erro:

            tratar_erro(erro)

    # UPDATE - Alteração

    def acao_alterar():

        try:

            dados = obter_dados()

            confirmacao = messagebox.askyesno(
                "Confirmação",
                "Deseja alterar este aeroporto?"
            )

            if not confirmacao:
                return

            quantidade = alterar_aeroporto(*dados)

            if quantidade == 0:

                messagebox.showwarning(
                    "Aviso",
                    "Aeroporto não encontrado."
                )

                return

            messagebox.showinfo(
                "Sucesso",
                "Aeroporto alterado com sucesso!"
            )

            limpar_campos()
            atualizar_tabela()

        except (ValueError, psycopg.Error) as erro:

            tratar_erro(erro)

    # DELETE - Exclusão

    def acao_excluir():

        codigo = entrada_codigo.get().strip().upper()

        if not codigo:

            messagebox.showwarning(
                "Aviso",
                "Informe o código do aeroporto."
            )

            return

        confirmacao = messagebox.askyesno(
            "Confirmação",
            f"Deseja excluir o aeroporto {codigo}?"
        )

        if not confirmacao:
            return

        try:

            quantidade = excluir_aeroporto(codigo)

            if quantidade == 0:

                messagebox.showwarning(
                    "Aviso",
                    "Aeroporto não encontrado."
                )

                return

            messagebox.showinfo(
                "Sucesso",
                "Aeroporto excluído com sucesso!"
            )

            limpar_campos()
            atualizar_tabela()

        except psycopg.Error as erro:

            tratar_erro(erro)

    # Selecionar aeroporto com duplo clique

    def selecionar_aeroporto(evento):

        selecionado = tabela.selection()

        if not selecionado:
            return

        valores = tabela.item(
            selecionado[0],
            "values"
        )

        entrada_codigo.delete(0, tk.END)
        entrada_codigo.insert(0, valores[0])

        acao_consultar()

    # Criação dos botões

    botoes = tk.Frame(janela)
    botoes.pack(pady=15)

    tk.Button(
        botoes,
        text="Incluir",
        width=12,
        command=acao_incluir
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        botoes,
        text="Consultar",
        width=12,
        command=acao_consultar
    ).grid(row=0, column=1, padx=5)

    tk.Button(
        botoes,
        text="Alterar",
        width=12,
        command=acao_alterar
    ).grid(row=0, column=2, padx=5)

    tk.Button(
        botoes,
        text="Excluir",
        width=12,
        command=acao_excluir
    ).grid(row=0, column=3, padx=5)

    tk.Button(
        botoes,
        text="Limpar",
        width=12,
        command=limpar_campos
    ).grid(row=0, column=4, padx=5)

    # Exibição da tabela

    tabela.pack(
        padx=20,
        pady=10,
        fill="both",
        expand=True
    )

    tabela.bind(
        "<Double-1>",
        selecionar_aeroporto
    )

    # Botão para atualizar os registros

    tk.Button(
        janela,
        text="Atualizar lista",
        command=atualizar_tabela
    ).pack(pady=5)

    # Botão para encerrar o programa

    tk.Button(
        janela,
        text="Sair",
        command=janela.destroy
    ).pack(pady=5)

    # Inicialização dos dados

    carregar_cidades()
    atualizar_tabela()

    # Mantém a janela em execução

    janela.mainloop()