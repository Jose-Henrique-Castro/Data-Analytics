def validar_aeroporto(codigo, nome, passageiros, capacidade, cidade):

    codigo = codigo.strip().upper()
    nome = nome.strip()

    if len(codigo) < 1 or len(codigo) > 4:
        raise ValueError(
            "O código deve possuir entre 1 e 4 caracteres."
        )

    if len(nome) < 1 or len(nome) > 60:
        raise ValueError(
            "O nome deve possuir entre 1 e 60 caracteres."
        )

    try:
        passageiros = int(passageiros) # casting por garantia
        capacidade = int(capacidade)
        cidade = int(cidade)

    except (ValueError, TypeError):
        raise ValueError(
            "Passageiros, capacidade e cidade devem ser números inteiros."
        )

    if passageiros < 0 or passageiros > 99999:
        raise ValueError(
            "A quantidade de passageiros deve estar entre 0 e 99999."
        )

    if capacidade < 0 or capacidade > 99999:
        raise ValueError(
            "A capacidade deve estar entre 0 e 99999."
        )

    return codigo, nome, passageiros, capacidade, cidade