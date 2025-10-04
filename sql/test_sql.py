import pandas as pd
from pandasql import sqldf
import sys

from rich.console import Console
from rich.table import Table

# --- Funções Auxiliares ---

def executar_query(query, vendas_df):
    """Executa uma consulta SQL em um DataFrame pandas."""
    return sqldf(query, {'vendas': vendas_df})

def imprimir_tabela(dataframe, titulo):
    """Cria e imprime uma tabela formatada no terminal usando rich."""
    
    console = Console()
    
    table = Table(title=titulo, show_header=True, header_style="bold magenta", border_style="green")
    
    for column in dataframe.columns:
        table.add_column(column, justify="left")
        
    for _, row in dataframe.iterrows():
        table.add_row(*[str(item) for item in row])
        
    console.print(table)

# --- Carregar os Dados ---
try:
    vendas = pd.read_csv("data/data_clean.csv", parse_dates=['Data'])
    print("✅ Dataset 'data/data_clean.csv' carregado com sucesso!")
except FileNotFoundError:
    print("❌ ERRO: O arquivo 'data/data_clean.csv' não foi encontrado.")
    print("Por favor, execute o 'run_pipeline.py' primeiro.")
    sys.exit(1)


# --- Teste da Consulta 1: Vendas Totais por Produto (Faturamento) ---
print("\n")
query1 = """
SELECT
    Produto,
    Categoria,
    SUM(Quantidade * Preco) AS Total_Vendas_Faturamento
FROM
    vendas
GROUP BY
    Produto,
    Categoria
ORDER BY
    Total_Vendas_Faturamento DESC;
"""
resultado1 = executar_query(query1, vendas)
imprimir_tabela(resultado1.head(10), "Top 10 Produtos com Maior Faturamento")


# --- Teste da Consulta 2: Menores Vendas em Junho (por Faturamento) ---
print("\n")
query2 = """
SELECT
    Produto,
    SUM(Quantidade * Preco) AS Faturamento_Junho
FROM
    vendas
WHERE
    strftime('%Y-%m', Data) = '2023-06'
GROUP BY
    Produto
ORDER BY
    Faturamento_Junho ASC;
"""
resultado2 = executar_query(query2, vendas)
imprimir_tabela(resultado2.head(10), "Top 10 Produtos com Menor Faturamento em Junho de 2023")


# --- Teste da Consulta 3: Menores Vendas em Junho (por Quantidade) ---
print("\n")
query3 = """
SELECT
    Produto,
    SUM(Quantidade) AS Quantidade_Vendida_Junho
FROM
    vendas
WHERE
    strftime('%Y-%m', Data) = '2023-06'
GROUP BY
    Produto
ORDER BY
    Quantidade_Vendida_Junho ASC;
"""
resultado3 = executar_query(query3, vendas)
imprimir_tabela(resultado3.head(10), "Top 10 Produtos com Menor Quantidade Vendida em Junho de 2023")


print("\n✅ Testes SQL concluídos com sucesso.")