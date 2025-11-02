# Exercício de Regras de Associação com Apriori
# Análise do mercado2.csv

# Instalação necessária: pip install apyori
import pandas as pd
from apyori import apriori

# Carregando a base de dados
base_mercado = pd.read_csv('mercado2.csv', header=None)

# Convertendo para o formato necessário (lista de listas)
transacoes = []
for i in range(len(base_mercado)):
    transacoes.append([str(base_mercado.values[i, j]) for j in range(len(base_mercado.columns)) 
                       if str(base_mercado.values[i, j]) != 'nan'])

print("=" * 80)
print("ANÁLISE DE REGRAS DE ASSOCIAÇÃO - SUPERMERCADO FRANCÊS")
print("=" * 80)
print(f"\nTotal de transações: {len(transacoes)}")

# ============================================================================
# a) Produtos vendidos pelo menos 28 vezes por semana (4 vezes/dia * 7 dias)
# ============================================================================
min_support_count = 28
total_transacoes = len(transacoes)
min_support = min_support_count / total_transacoes

print(f"\n{'='*80}")
print("QUESTÃO A) Suporte mínimo para produtos vendidos 28 vezes na semana")
print(f"{'='*80}")
print(f"Min Support Count: {min_support_count}")
print(f"Min Support (calculado): {min_support:.4f} ({min_support_count}/{total_transacoes})")

# Executando o algoritmo Apriori com suporte mínimo
regras_a = list(apriori(transacoes, min_support=min_support))
print(f"\nResultado: {len(regras_a)} conjuntos de itens frequentes encontrados")

# ============================================================================
# b) Adicionando confiança = 0.2 e lift = 3
# ============================================================================
print(f"\n{'='*80}")
print("QUESTÃO B) Com confiança = 0.2 e lift = 3")
print(f"{'='*80}")

regras_b = list(apriori(transacoes, 
                        min_support=min_support,
                        min_confidence=0.2,
                        min_lift=3))

print(f"Registros retornados: {len(regras_b)}")

# ============================================================================
# c) Visualização dos dados com comentários
# ============================================================================
print(f"\n{'='*80}")
print("QUESTÃO C) Processamento e visualização das regras")
print(f"{'='*80}")

# Usando as regras da questão B para análise
resultados = regras_b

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
rules_df_lift = rules_df.sort_values(by='lift', ascending=False)

print("\nTop 10 regras ordenadas por LIFT:")
print(rules_df_lift.head(10).to_string())

# ============================================================================
# d) Ordenação por confiança
# ============================================================================
print(f"\n{'='*80}")
print("QUESTÃO D) Regra com maior confiança")
print(f"{'='*80}")

# Ordena o DataFrame pelo valor de confiança em ordem decrescente
rules_df_conf = rules_df.sort_values(by='confianca', ascending=False)

print("\nTop 10 regras ordenadas por CONFIANÇA:")
print(rules_df_conf.head(10).to_string())

if len(rules_df_conf) > 0:
    maior_confianca = rules_df_conf.iloc[0]['confianca']
    print(f"\n{'='*80}")
    print(f"RESPOSTA: A regra com maior confiança tem valor: {maior_confianca:.4f}")
    print(f"{'='*80}")
    print("\nDetalhes da regra com maior confiança:")
    print(f"  Antecedente (A): {rules_df_conf.iloc[0]['A']}")
    print(f"  Consequente (B): {rules_df_conf.iloc[0]['B']}")
    print(f"  Suporte: {rules_df_conf.iloc[0]['suporte']:.4f}")
    print(f"  Confiança: {rules_df_conf.iloc[0]['confianca']:.4f}")
    print(f"  Lift: {rules_df_conf.iloc[0]['lift']:.4f}")
else:
    print("\nNenhuma regra encontrada com os parâmetros especificados.")

print("\n" + "="*80)
print("ANÁLISE CONCLUÍDA")
print("="*80)
