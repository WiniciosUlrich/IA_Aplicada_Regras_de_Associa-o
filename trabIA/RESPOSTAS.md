# RESPOSTAS - Exercício de Regras de Associação

## Base de Dados
- **Arquivo**: mercado2.csv
- **Total de transações**: 7501
- **Descrição**: Histórico de compras de um supermercado francês durante 1 semana

---

## QUESTÃO A) Suporte Mínimo para Produtos Vendidos 28 Vezes na Semana

**Cálculo do Suporte:**
- Produtos vendidos pelo menos 4 vezes ao dia = 4 × 7 dias = **28 vendas na semana**
- Suporte mínimo = 28 / 7501 = **0.0037** (ou 0.37%)

**Resultado:**
- **1104 conjuntos de itens frequentes** foram encontrados
- Isso significa que há 1104 combinações de produtos que atendem ao critério mínimo de aparecer em pelo menos 28 transações

---

## QUESTÃO B) Aplicando Confiança = 0.2 e Lift = 3

**Parâmetros:**
- Suporte mínimo: 0.0037
- Confiança mínima: 0.2 (20%)
- Lift mínimo: 3

**Resultado:**
- **44 registros** (regras de associação) foram retornados
- Essas são regras que possuem forte correlação (lift ≥ 3) e confiabilidade razoável (confiança ≥ 20%)

---

## QUESTÃO C) Comentários sobre o Código de Visualização

```python
# Listas para armazenar os componentes das regras
A = []           # Lista para armazenar o antecedente (lado esquerdo da regra)
B = []           # Lista para armazenar o consequente (lado direito da regra)
suporte = []     # Lista para armazenar o valor de suporte
confianca = []   # Lista para armazenar o valor de confiança
lift = []        # Lista para armazenar o valor de lift

# Loop para processar cada resultado retornado pelo algoritmo Apriori
for resultado in resultados:
    s = resultado[1]                    # Extrai o valor de suporte (índice 1)
    result_rules = resultado[2]         # Extrai as regras de associação (índice 2)
    
    # Loop interno para processar cada regra individual
    for result_rule in result_rules:
        a = list(result_rule[0])        # Converte o antecedente para lista
        b = list(result_rule[1])        # Converte o consequente para lista
        c = result_rule[2]              # Extrai o valor de confiança
        l = result_rule[3]              # Extrai o valor de lift
        
        # Adiciona os valores nas respectivas listas
        A.append(a)
        B.append(b)
        suporte.append(s)
        confianca.append(c)
        lift.append(l)

# Cria um DataFrame do pandas com todas as regras extraídas
rules_df = pd.DataFrame({
    'A': A,                   # Coluna com antecedentes
    'B': B,                   # Coluna com consequentes
    'suporte': suporte,       # Coluna com valores de suporte
    'confianca': confianca,   # Coluna com valores de confiança
    'lift': lift              # Coluna com valores de lift
})

# Ordena o DataFrame pelo valor de lift em ordem decrescente (maior para menor)
rules_df.sort_values(by='lift', ascending=False)
```

**O que acontece em cada linha:**
1. **Inicialização de listas vazias**: Prepara estruturas para armazenar dados
2. **Loop externo**: Itera sobre cada conjunto de itens frequentes retornado pelo Apriori
3. **Extração do suporte**: Captura a métrica de frequência do itemset
4. **Extração das regras**: Acessa as regras de associação geradas
5. **Loop interno**: Processa cada regra individual
6. **Conversão para listas**: Transforma os frozensets em listas manipuláveis
7. **Extração de métricas**: Captura confiança e lift de cada regra
8. **Armazenamento**: Adiciona todos os valores nas listas correspondentes
9. **Criação do DataFrame**: Organiza os dados em formato tabular para análise
10. **Ordenação por lift**: Organiza as regras da mais relevante (maior lift) para a menos relevante

---

## QUESTÃO D) Regra com Maior Confiança

**Resposta: 0.6111 (61.11%)**

### Detalhes da Regra:
- **Antecedente (A)**: ['tomatoes', 'olive oil'] (tomates e azeite de oliva)
- **Consequente (B)**: ['spaghetti'] (espaguete)
- **Interpretação**: Quando um cliente compra tomates E azeite de oliva, há **61.11% de probabilidade** de também comprar espaguete
- **Suporte**: 0.0044 (0.44% das transações contêm todos esses itens)
- **Lift**: 3.51 (a combinação é 3.51 vezes mais provável do que se os itens fossem independentes)

### Top 3 Regras por Confiança:
1. **{tomatoes, olive oil} → {spaghetti}** - Confiança: 61.11%
2. **{ground beef, cooking oil} → {spaghetti}** - Confiança: 57.14%
3. **{eggs, red wine} → {spaghetti}** - Confiança: 52.83%

### Insight de Negócio:
As regras com maior confiança mostram forte associação com **espaguete**, sugerindo que este é um item central nas compras. Clientes que compram ingredientes típicos de culinária italiana (tomates, azeite) têm alta probabilidade de comprar massa.

---

## Resumo das Métricas

- **Suporte**: Frequência com que os itens aparecem juntos
- **Confiança**: Probabilidade condicional de comprar B dado que comprou A
- **Lift**: Quanto a regra é mais forte que o acaso (>1 indica correlação positiva, >3 é considerado forte)
