# exemplo_execucao.py
from calculo_custo_recursivo import calcular_custo_recursivo
from calculo_custo_memorization import calcular_custo_memo
from calculo_custo_bottomup import calcular_custo_bottomup


lista_consumo_diario = [3, 2, 5, 4, 6]
estoque_inicial = 5
custo_reposicao = 10
capacidade_reposicao = 5

print("===== SIMULACAO DE CONSUMO DE INSUMOS =====")
print(f"Consumo diário: {lista_consumo_diario}")
print(f"Estoque inicial: {estoque_inicial}")
print(f"Custo de reposição: R${custo_reposicao}")
print(f"Capacidade de reposição: {capacidade_reposicao} unidades\n")

resultado_recursivo = calcular_custo_recursivo(lista_consumo_diario, 0, estoque_inicial, custo_reposicao, capacidade_reposicao)
resultado_memo = calcular_custo_memo(lista_consumo_diario, 0, estoque_inicial, custo_reposicao, capacidade_reposicao, {})
resultado_bottomup = calcular_custo_bottomup(lista_consumo_diario, estoque_inicial, custo_reposicao, capacidade_reposicao)

print("---- Resultados ----")
print(f"Recursivo: {resultado_recursivo}")
print(f"Memoization: {resultado_memo}")
print(f"Bottom-Up: {resultado_bottomup}")

# confirma que todos são iguais
if resultado_recursivo == resultado_memo == resultado_bottomup:
    print("\n Todos os métodos retornaram o mesmo custo mínimo total!")
else:
    print("\n Os métodos retornaram resultados diferentes. Verifique a lógica.")
