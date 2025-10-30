def calcular_custo_bottomup(lista_consumo_diario, estoque_inicial, custo_reposicao, capacidade_reposicao):
    dias_totais = len(lista_consumo_diario)
    estoque_maximo = capacidade_reposicao * 2  # limite arbitrario de estoque
    tabela_dp = [[float('inf')] * (estoque_maximo + 1) for _ in range(dias_totais + 1)]

    # ultimo dia = custo zero
    for estoque in range(estoque_maximo + 1):
        tabela_dp[dias_totais][estoque] = 0

    # percorre de tras pra frente (dia n → dia 0)
    for dia in range(dias_totais - 1, -1, -1):
        for estoque in range(estoque_maximo + 1):
            consumo_do_dia = lista_consumo_diario[dia]
            if consumo_do_dia > estoque:
                # precisa repor
                novo_estoque = min(estoque_maximo, estoque + capacidade_reposicao - consumo_do_dia)
                tabela_dp[dia][estoque] = custo_reposicao + tabela_dp[dia + 1][novo_estoque]
            else:
                estoque_restante = estoque - consumo_do_dia
                custo_sem_repor = tabela_dp[dia + 1][estoque_restante]
                estoque_reposto = min(estoque_maximo, estoque_restante + capacidade_reposicao)
                custo_com_repor = custo_reposicao + tabela_dp[dia + 1][estoque_reposto]
                tabela_dp[dia][estoque] = min(custo_sem_repor, custo_com_repor)

    return tabela_dp[0][estoque_inicial]
