import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt
import os

os.makedirs("figures/forecasting", exist_ok=True)

def prever_vendas(input_path='data/data_clean.csv'):
    """
    Treina um modelo Prophet para prever o faturamento diário
    e gera um gráfico com a previsão para os próximos 90 dias.
    """
    print("\n\n=============================================")
    print("      PARTE 4: PREVISÃO DE VENDAS (FORECASTING)      ")
    print("=============================================")

    if not os.path.exists(input_path):
        print(f"Erro: O arquivo de dados limpos '{input_path}' não foi encontrado.")
        return

    df = pd.read_csv(input_path, parse_dates=['Data'])
    df['Total_Venda'] = df['Quantidade'] * df['Preco']

    # Preparar os dados 
    df_prophet = df.groupby('Data').agg(Total_Venda=('Total_Venda', 'sum')).reset_index()
    df_prophet.rename(columns={'Data': 'ds', 'Total_Venda': 'y'}, inplace=True)

    print(f"Dados agregados por dia, resultando em {len(df_prophet)} pontos na série temporal.")

    # Instanciar e Treinar o Modelo
    model = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
    
    print("\nIniciando o treinamento do modelo de forecasting...")
    model.fit(df_prophet)
    print("Treinamento concluído.")

    # Criar um dataframe com as datas futuras para a previsão
    future = model.make_future_dataframe(periods=90)
    
    # Realizar a Previsão
    print("\nRealizando a previsão para os próximos 90 dias...")
    forecast = model.predict(future)

    # Visualizar a Previsão
    print("Gerando o gráfico da previsão...")
    fig = model.plot(forecast, xlabel='Data', ylabel='Faturamento Previsto (R$)')
    plt.title('Previsão de Faturamento Diário para os Próximos 90 Dias')
    ax = fig.gca()
    ax.axvline(df_prophet['ds'].max(), color='r', linestyle='--', lw=2, label='Início da Previsão')
    ax.legend()
    plt.tight_layout()

    output_fig_path = 'figures/forecasting/previsao_vendas_90dias.png'
    plt.savefig(output_fig_path)
    plt.close()
    print(f"Gráfico de previsão de vendas salvo em: {output_fig_path}")

    # Visualizar os componentes da série temporal (tendência e sazonalidade)
    fig_components = model.plot_components(forecast)
    output_components_path = 'figures/forecasting/previsao_componentes.png'
    plt.savefig(output_components_path)
    plt.close()
    print(f"Gráfico de componentes da previsão salvo em: {output_components_path}")


if __name__ == '__main__':
    prever_vendas()