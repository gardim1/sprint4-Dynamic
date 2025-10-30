def calcular_custo_recursivo(lista_consumo_diario, dia_atual, estoque_restante, custo_reposicao, capacidade_reposicao):
    #se ja passamos do último dia, nao ha mais custo
    if dia_atual == len(lista_consumo_diario):
        return 0

    consumo_do_dia = lista_consumo_diario[dia_atual]

    # se o consumo do dia eh maior que o estoque, eh obrigatorio repor
    if consumo_do_dia > estoque_restante:
        novo_estoque = estoque_restante + capacidade_reposicao - consumo_do_dia
        return custo_reposicao + calcular_custo_recursivo(lista_consumo_diario, dia_atual + 1, novo_estoque, custo_reposicao, capacidade_reposicao)

    # caso contrário podemos decidir entre repor ou não
    custo_sem_repor = calcular_custo_recursivo(lista_consumo_diario, dia_atual + 1, estoque_restante - consumo_do_dia, custo_reposicao, capacidade_reposicao)
    custo_com_reposicao = custo_reposicao + calcular_custo_recursivo(lista_consumo_diario, dia_atual + 1, estoque_restante - consumo_do_dia + capacidade_reposicao, custo_reposicao, capacidade_reposicao)

    return min(custo_sem_repor, custo_com_reposicao)
