import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("figures/analysis", exist_ok=True)

def realizar_analises_pedidas(df):
    print("\n=============================================")
    print("    PARTE 1: ANÁLISES SOLICITADAS NO TESTE   ")
    print("=============================================")

    # --- Análise de Vendas por Produto (Faturamento) ---
    print("\n--- Total de Vendas por Produto ---")
    vendas_por_produto = df.groupby('Produto')['Total_Venda'].sum().sort_values(ascending=False)
    print(vendas_por_produto)
    
    produto_mais_vendido = vendas_por_produto.idxmax()
    valor_mais_vendido = vendas_por_produto.max()
    print(f"\n-> Produto com maior total de vendas: '{produto_mais_vendido}' (R$ {valor_mais_vendido:.2f})")

    # --- Gráfico de Barras do Faturamento por Produto ---
    print("\n--- Gerando Gráfico de Faturamento por Produto ---")
    plt.figure(figsize=(12, 8))
    sns.barplot(x=vendas_por_produto.values, y=vendas_por_produto.index, palette='plasma', orient='h')
    plt.title('Faturamento Total por Produto em 2023')
    plt.xlabel('Faturamento Total (R$)')
    plt.ylabel('Produto')
    plt.xscale('log') 
    plt.tight_layout()
    for index, value in enumerate(vendas_por_produto):
        if vendas_por_produto.index[index].lower() == 'notebook':
            plt.text(value * 0.60, index, f' R$ {value:,.2f}', va='center', ha='center', color='white', fontweight='bold')
        else:
            plt.text(value, index, f' R$ {value:,.2f}', va='center')
    plt.savefig('figures/analysis/faturamento_por_produto.png')
    plt.close()

    # --- Gráfico de Quantidade Total Vendida por Produto ---
    print("\n--- Gerando Gráfico de Quantidade Total Vendida por Produto ---")
    quantidade_por_produto = df.groupby('Produto')['Quantidade'].sum().sort_values(ascending=False)
    plt.figure(figsize=(12, 8))
    sns.barplot(x=quantidade_por_produto.values, y=quantidade_por_produto.index, palette='viridis', orient='h')
    plt.title('Quantidade Total Vendida por Produto em 2023')
    plt.xlabel('Unidades Vendidas')
    plt.ylabel('Produto')
    plt.tight_layout()
    for index, value in enumerate(quantidade_por_produto):
        plt.text(value, index, f' {value:,.0f}', va='center')
    plt.savefig('figures/analysis/quantidade_por_produto.png')
    plt.close()
    
    produto_mais_vendido_qtd = quantidade_por_produto.idxmax()
    valor_mais_vendido_qtd = quantidade_por_produto.max()
    print(f"\n-> Produto com maior número de unidades vendidas: '{produto_mais_vendido_qtd}' ({valor_mais_vendido_qtd} unidades)")

    # --- Tendência Mensal ---
    print("\n--- Gráfico de Tendência de Vendas Mensais ---")
    df['Mes'] = df['Data'].dt.to_period('M')
    vendas_mensais = df.groupby('Mes')['Total_Venda'].sum().reset_index()
    vendas_mensais['Mes'] = vendas_mensais['Mes'].dt.to_timestamp()
    plt.figure(figsize=(14, 7))
    sns.lineplot(data=vendas_mensais, x='Mes', y='Total_Venda', marker='o')
    plt.title('Tendência de Vendas Mensais em 2023 (Análise Solicitada)')
    plt.xlabel('Mês')
    plt.ylabel('Total de Vendas (R$)')
    plt.xticks(vendas_mensais['Mes'], vendas_mensais['Mes'].dt.strftime('%b'), rotation=45)
    plt.tight_layout()
    plt.savefig('figures/analysis/tendencia_vendas_mensais.png')
    plt.close()

    # --- Insights ---
    print("\n--- Insights ---")
    print("1) Eletrônicos dominam o faturamento, puxados por Notebook, Cãmera e Smartphone.")
    print("   → Foco em marketing e estoque desses produtos.")
    print("2) Picos em Março, Julho e Novembro/Dezembro (férias, Black Friday, Natal). Setembro e outubro possuem numero de vendas elevado")
    print("   → Planejar campanhas e estoque para alta e criar promoções na baixa.")

def realizar_analises_extras(df):
    print("\n\n=============================================")
    print("        PARTE 2: ANÁLISES EXTRAS             ")
    print("=============================================")

    # --- Heatmap Produto vs Mês ---
    print("\n--- Heatmap de Vendas: Produto vs Mês ---")
    df['Mes_Nome'] = df['Data'].dt.strftime('%b')
    meses_ordem = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    heatmap_data = df.pivot_table(index='Produto', columns='Mes_Nome',
                                  values='Total_Venda', aggfunc='sum', fill_value=0).reindex(columns=meses_ordem)
    plt.figure(figsize=(12, 8))
    sns.heatmap(heatmap_data, cmap='YlGnBu', annot=False, fmt=".0f")
    plt.title('Heatmap de Vendas por Produto ao Longo dos Meses')
    plt.xlabel('Mês')
    plt.ylabel('Produto')
    plt.tight_layout()
    plt.savefig('figures/analysis/heatmap_produto_mes.png')
    plt.close()

    # --- Insights extras ---
    print("\n3) O heatmap confirma que os eletrônicos são os favoritos principalmente em novembro.")
    print("\n4) O gráfico de quantidade/produto nos mostra que os mais vendidos são bebidas e alimentos, seguidos de roupas.")


def main(input_path='data/data_clean.csv'):
    print("\nIniciando a análise de dados...")
    if not os.path.exists(input_path):
        print(f"Erro: Arquivo '{input_path}' não encontrado.")
        return
    df = pd.read_csv(input_path, parse_dates=['Data'])
    df['Total_Venda'] = df['Quantidade'] * df['Preco']
    realizar_analises_pedidas(df)
    realizar_analises_extras(df)
    print("\nAnálise concluída com sucesso.")

if __name__ == '__main__':
    main()
