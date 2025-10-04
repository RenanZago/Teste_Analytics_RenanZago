import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -----------------------------
# Carregar dados
# -----------------------------
# Garante que o script de simulação foi executado antes
if not os.path.exists("data/data_raw.csv"):
    print("O arquivo 'data_raw.csv' não foi encontrado.")
    print("Por favor, execute o script 'simulate_dataset.py' primeiro para gerar os dados.")
    exit()

df = pd.read_csv("data/data_raw.csv")
os.makedirs("figures/cleaning", exist_ok=True)

print("Dimensões iniciais:", df.shape)
print(df.head())

# -----------------------------
# Diagnóstico exploratório
# -----------------------------
print("\n--- Tipos iniciais ---")
print(df.dtypes)

print("\n--- Valores nulos ---")
print(df.isna().sum())

print("\n--- Duplicatas ---")
print("Duplicatas detectadas:", df.duplicated().sum())

print("\n--- Distribuição de anos em Data ---")
df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
print(df["Data"].dt.year.value_counts(dropna=False))

print("\n--- Estatísticas de Preco ---")
print(df["Preco"].describe())

print("\n--- Amostra de Preco com vírgula ---")
print(df["Preco"].astype(str).str.contains(",", regex=False).sum(), "valores com vírgula")

print("\n--- Quantidades inválidas ---")
print("≤0 ou nulas:", ((df["Quantidade"].fillna(0) <= 0)).sum())

print("\n--- Produtos com strings suspeitas ---")
print(df["Produto"].astype(str).str.contains("err|#|teste", case=False, na=False).sum(), "itens")

# -----------------------------
# Limpeza de dados
# -----------------------------
print("\n--- Iniciando a limpeza dos dados ---")
# Corrigir Preco com vírgula e converter para float
df["Preco"] = (
    df["Preco"]
    .astype(str)
    .str.replace(",", ".", regex=False)
    .replace("nan", np.nan)
    .astype(float)
)

# Produto ausente -> "Desconhecido"
df["Produto"].fillna("Desconhecido", inplace=True)

# Preço ausente -> mediana por categoria
df["Preco"] = df.groupby("Categoria")["Preco"].transform(
    lambda x: x.fillna(x.median())
)

# Quantidade ausente -> remover registros
df.dropna(subset=['Quantidade'], inplace=True)

# Quantidades negativas ou zero -> descartar
df = df[df["Quantidade"] > 0]

# Datas faltantes ou fora de 2023 -> descartar
df.dropna(subset=['Data'], inplace=True)
df = df[df["Data"].dt.year == 2023]

# Remover duplicatas
df.drop_duplicates(inplace=True)

# Tratar outliers de preço com IQR por produto
def tratar_outliers(grupo):
    q1 = grupo["Preco"].quantile(0.25)
    q3 = grupo["Preco"].quantile(0.75)
    iqr = q3 - q1
    limite_inf = q1 - 1.5 * iqr
    limite_sup = q3 + 1.5 * iqr
    return grupo[(grupo["Preco"] >= limite_inf) & (grupo["Preco"] <= limite_sup)]

df = df.groupby("Produto", group_keys=False).apply(tratar_outliers)

# Padronizar strings
for col in ["Produto", "Categoria"]:
    df[col] = df[col].astype(str)
    # 1. Remove caracteres especiais, mantendo letras, acentos, NÚMEROS e espaços
    df[col] = df[col].str.replace(r'[^a-zA-ZÀ-ú0-9,.\s]', '', regex=True)
    # 2. Remove espaços extras no início e no fim
    df[col] = df[col].str.strip()
    # 3. Capitaliza de forma consistente
    df[col] = df[col].str.title()

# -----------------------------
# Comparativo Pré vs Pós-Clean
# -----------------------------
df_raw_plot = pd.read_csv("data/data_raw.csv", parse_dates=["Data"])
df_raw_plot["Preco"] = (
    df_raw_plot["Preco"].astype(str)
    .str.replace(",", ".", regex=False)
    .replace("nan", np.nan)
    .astype(float)
)

# Boxplot de preços
plt.figure(figsize=(16, 7))
plt.subplot(1, 2, 1)
sns.boxplot(x="Categoria", y="Preco", data=df_raw_plot)
plt.title("Pré-clean (com outliers)")
plt.yscale("log")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Preço (R$)")

plt.subplot(1, 2, 2)
sns.boxplot(x="Categoria", y="Preco", data=df)
plt.title("Pós-clean (outliers tratados)")
plt.yscale("log")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Preço (R$)")
plt.tight_layout()
plt.savefig("figures/cleaning/boxplot_pre_vs_post.png")
plt.close()

# Histograma de anos
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.hist(df_raw_plot["Data"].dt.year.dropna(), bins=[2021.5, 2022.5, 2023.5, 2024.5],
         rwidth=0.8, color="steelblue", edgecolor="black")
plt.xticks([2022, 2023, 2024])
plt.title("Pré-clean: Distribuição de anos")
plt.xlabel("Ano")
plt.ylabel("Frequência")

plt.subplot(1, 2, 2)
plt.hist(df["Data"].dt.year.dropna(), bins=[2022.5, 2023.5, 2024.5],
         rwidth=0.8, color="seagreen", edgecolor="black")
plt.xticks([2023])
plt.title("Pós-clean: Distribuição de anos")
plt.xlabel("Ano")
plt.ylabel("Frequência")
plt.tight_layout()
plt.savefig("figures/cleaning/hist_anos_pre_vs_post.png")
plt.close()

# Valores faltantes
missing_pre = df_raw_plot.isna().sum()
missing_post = df.isna().sum()

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
missing_pre.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Pré-clean: Valores faltantes")
plt.xticks(rotation=45)

plt.subplot(1, 2, 2)
missing_post.plot(kind="bar", color="lightgreen", edgecolor="black")
plt.title("Pós-clean: Valores faltantes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("figures/cleaning/missing_pre_vs_post.png")
plt.close()

# -----------------------------
# Estatísticas finais
# -----------------------------
print("\nDimensões após limpeza:", df.shape)
print(df.head())

# -----------------------------
# Exportar
# -----------------------------
df.to_csv("data/data_clean.csv", index=False, encoding="utf-8-sig")
print("\nDataset limpo salvo em data/data_clean.csv")
print("Visualizações dos problemas salvas na pasta 'figures'.")