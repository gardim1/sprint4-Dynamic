def calcular_custo_memo(lista_consumo_diario, dia_atual, estoque_restante, custo_reposicao, capacidade_reposicao, memoria):
    if dia_atual == len(lista_consumo_diario):
        return 0

    chave_memoria = (dia_atual, estoque_restante)
    if chave_memoria in memoria:
        return memoria[chave_memoria]

    consumo_do_dia = lista_consumo_diario[dia_atual]

    if consumo_do_dia > estoque_restante:
        novo_estoque = estoque_restante + capacidade_reposicao - consumo_do_dia
        memoria[chave_memoria] = custo_reposicao + calcular_custo_memo(lista_consumo_diario, dia_atual + 1, novo_estoque, custo_reposicao, capacidade_reposicao, memoria)
    else:
        custo_sem_repor = calcular_custo_memo(lista_consumo_diario, dia_atual + 1, estoque_restante - consumo_do_dia, custo_reposicao, capacidade_reposicao, memoria)
        custo_com_reposicao = custo_reposicao + calcular_custo_memo(lista_consumo_diario, dia_atual + 1, estoque_restante - consumo_do_dia + capacidade_reposicao, custo_reposicao, capacidade_reposicao, memoria)
        memoria[chave_memoria] = min(custo_sem_repor, custo_com_reposicao)

    return memoria[chave_memoria]
