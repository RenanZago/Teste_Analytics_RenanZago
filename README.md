# Teste de Analytics - Renan Zago

## Visão Geral

Este repositório contém a resolução do teste técnico para a vaga de Estagiário(a) em Analytics na Quod. O projeto abrange desde a simulação de um dataset de vendas até a limpeza, análise exploratória e extração de insights, culminando em um relatório com recomendações.

## Estrutura do Repositório

O projeto está organizado da seguinte forma:

```
Teste_Analytics_RenanZago/
│
├── data/
│   ├── data_raw.csv         # Dados brutos simulados
│   └── data_clean.csv       # Dataset final, após o processo de limpeza.
│
├── figures/
│   ├── analysis/            # Gráficos da análise exploratória (EDA).
│   ├── cleaning/            # Gráficos do processo de limpeza.
│   └── forecasting/         # Gráficos da previsão de vendas.
│
├── sql/
│   ├── consultas_sql.sql    # Queries SQL para análise de vendas.
│   └── test_sql.py          # Script para validar as consultas SQL.
│
├── src/
│   ├── simulate_dataset.py  # Script para gerar o dataset de vendas bruto.
│   ├── cleaning.py          # Script para limpar e pré-processar os dados.
│   ├── analysis.py          # Script para análise exploratória e geração de insights.
│   └── forecasting.py       # Script para criar o modelo de previsão de vendas.
│
├── relatorio_insights.md    # Relatório final com a síntese dos insights e recomendações.
├── requirements.txt         # Lista de dependências Python para o projeto.
├── run_pipeline.py          # Script principal para orquestrar a execução completa.
├── reset_project.py         # Script para limpar todos os arquivos gerados.
└── README.md                # Este arquivo.
```

## Como Executar o Projeto

Para reproduzir todos os resultados, desde a criação dos dados até a limpeza final, siga os passos abaixo.

### Pré-requisitos

- Python 3.8 ou superior
- `pip` e `venv`

### 1. Clonar o Repositório

```bash
git clone https://github.com/RenanZago/Teste_Analytics_RenanZago.git
cd Teste_Analytics_RenanZago
```

### 2. Configurar o Ambiente Virtual

É altamente recomendado criar um ambiente virtual para isolar as dependências do projeto.

```bash
# Criar o ambiente virtual
python -m venv venv

# Ativar o ambiente
# No Windows:
.\venv\Scripts\activate
# No macOS/Linux:
source venv/bin/activate
```

### 3. Instalar as Dependências

Instale todas as bibliotecas necessárias com um único comando:

```bash
pip install -r requirements.txt
```

### 4. Executar o Pipeline Completo
Execute o script `run_pipeline.py` para automatizar todo o processo. Ele irá gerar os dados, limpá-los, realizar a análise e criar a previsão, salvando os resultados nas pastas `data` e `figures`. Ele também vai executar o `test_sql.py` para validar as consultas SQL

```bash
python run_pipeline.py
```

### 5. Análise e Resultados
Os resultados e as análises podem ser encontrados nos seguintes arquivos:

- `figures/`: Contém todas as visualizações geradas para análise, limpeza e previsão.  
- `sql/consultas_sql.sql`: Respostas em SQL para a Parte 2 do teste.  
- `relatorio_insights.md`: Relatório final com as conclusões e recomendações estratégicas.  

## Suposições
Durante a simulação e análise, algumas suposições foram feitas:

- A sazonalidade de vendas foi simulada com pesos maiores para meses de férias e datas comemorativas (como Black Friday e Natal).  
- A imputação de preços faltantes foi realizada utilizando a mediana da categoria do produto para evitar distorções.  
- A remoção de outliers de preço foi feita usando o método IQR (Intervalo Interquartil) agrupado por produto, garantindo que a variação de preço dentro de um mesmo item seja consistente.