# 🧠 Sprint 4 – Dynamic Programming (Challenge DASA)

## 🧩 Contexto do Problema

Nas unidades laboratoriais da DASA, o consumo diário de **insumos** (reagentes e descartáveis) varia de acordo com o número de amostras processadas.  
Quando o controle de estoque não é preciso, há dois grandes problemas:
- Falta de insumos, que atrasa os exames.
- Excesso de compra, que gera desperdício.

O objetivo desta sprint é **modelar o problema de reposição de insumos usando Programação Dinâmica**, para encontrar o **custo mínimo total de reposição** ao longo de vários dias, garantindo disponibilidade e reduzindo desperdício.

---

## 🎯 Objetivo da Solução

Criar um simulador que determine **quando repor insumos** de forma ótima, minimizando o custo total (custo de reposição + custo de falta de material), usando três versões do mesmo algoritmo:

1. **Versão Recursiva**  
2. **Versão com Memoization (Top-Down)**  
3. **Versão Iterativa (Bottom-Up)**  

Cada abordagem soluciona o mesmo problema com complexidade e desempenho diferentes.

---

## ⚙️ Estrutura do Projeto

```
📦 dasa_sprint4_dynamic_programming
├── calculo_custo_recursivo.py
├── calculo_custo_memoization.py
├── calculo_custo_bottomup.py
└── exemplos/
    └── exemplo_execucao.txt
```

---

## 🧠 Formulação do Problema

| Elemento | Descrição |
|-----------|------------|
| **Estado** | `custo_minimo(dia_atual, estoque_restante)` = custo mínimo de operar do `dia_atual` até o último dia com o estoque atual. |
| **Decisão** | Repor ou não repor insumos no início de cada dia. |
| **Transição** | Se o consumo do dia for maior que o estoque, é obrigatório repor. Caso contrário, testamos os dois cenários e escolhemos o menor custo. |
| **Função Objetivo** | Minimizar o custo total de reposição durante o período. |
| **Base** | Quando `dia_atual == len(lista_consumo_diario)`, o custo é `0` (fim da simulação). |

---

## 🧩 Versões Implementadas

### 🌀 1. Versão Recursiva

Arquivo: `calculo_custo_recursivo.py`

Nesta versão, o algoritmo percorre cada dia de forma recursiva, testando as duas possibilidades:
- **Sem reposição:** consome o estoque existente.  
- **Com reposição:** adiciona o custo de compra e repõe o estoque.

**No contexto do problema:**  
Esta forma representa o **raciocínio manual de um gestor** que decide dia a dia se deve comprar mais insumos.  
Porém, ela recalcula os mesmos cenários várias vezes — o que serve para mostrar **a base da lógica da programação dinâmica**.

---

### ⚡ 2. Versão com Memoization (Top-Down)

Arquivo: `calculo_custo_memoization.py`

Nesta versão, o algoritmo usa um **dicionário `memoria`** para armazenar resultados já calculados.  
Assim, se o sistema já sabe o custo mínimo de um determinado dia com certo estoque, ele **não recalcula** novamente.

**No contexto do problema:**  
Esta versão simula um **sistema inteligente de previsão de estoque**, que aprende com os resultados anteriores e evita reprocessamentos.  
Isso representa um laboratório que já possui **dados históricos** e usa-os para **prever com eficiência** a necessidade de reposição.

---

### 🧮 3. Versão Iterativa (Bottom-Up)

Arquivo: `calculo_custo_bottomup.py`

Aqui, o cálculo é feito **de trás pra frente** (último dia → primeiro dia).  
Montamos uma tabela `tabela_dp[dia][estoque]` com todos os custos possíveis e escolhemos o menor.

**No contexto do problema:**  
Essa abordagem reflete um **sistema automatizado de planejamento de estoque**, que gera uma **tabela completa de decisões ideais**.  
Ela é **mais rápida e escalável**, sendo o modelo que realmente poderia ser usado na DASA para prever compras semanais.

---

## 🧾 Exemplo de Execução

```python
lista_consumo_diario = [3, 2, 5, 4, 6]  # consumo real dos dias
estoque_inicial = 5
custo_reposicao = 10
capacidade_reposicao = 5

# Todas as versões retornam o mesmo custo mínimo total
print("Recursivo:", calcular_custo_recursivo(lista_consumo_diario, 0, estoque_inicial, custo_reposicao, capacidade_reposicao))
print("Memoization:", calcular_custo_memo(lista_consumo_diario, 0, estoque_inicial, custo_reposicao, capacidade_reposicao, {}))
print("Bottom-Up:", calcular_custo_bottomup(lista_consumo_diario, estoque_inicial, custo_reposicao, capacidade_reposicao))
```

📊 **Saída esperada:**  
```
Recursivo: 30  
Memoization: 30  
Bottom-Up: 30
```

Todas as versões retornam o mesmo resultado — garantindo **consistência lógica** entre as abordagens.

---

## 💬 Conclusão

A Programação Dinâmica foi aplicada aqui para **otimizar o controle de insumos** usados em exames laboratoriais da DASA.  
Cada versão do algoritmo representa um nível de **maturidade tecnológica**:

| Versão | Analogia prática | Vantagem principal |
|--------|------------------|--------------------|
| Recursiva | Planejamento manual | Clareza lógica |
| Memoization | Sistema que aprende com histórico | Performance |
| Bottom-Up | Sistema preditivo e automatizado | Escalabilidade |

Com isso, o sistema consegue **prever custos, reduzir desperdício e evitar falta de insumos**, melhorando a eficiência operacional do laboratório.

---

## 👨‍💻 Integrantes

- **Camila Feitosa** — RM 558808  
- **Gabriel Miranda** — RM 559102  
- **Gustavo Berlanga** — RM 555298  
- **Leonardo Taschin** — RM 554583  
- **Vinicius Gardim** — RM 556013
