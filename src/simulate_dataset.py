import pandas as pd
import numpy as np
import random
from datetime import datetime
import os

# -----------------------------
# Configuração
# -----------------------------
os.makedirs("data", exist_ok=True)
num_registros = 20000
random.seed(42)
np.random.seed(42)

# Catálogo de produtos (tentei simular um catálogo com grande variedade de produtos e muitos registros para chegar em algo perto do real)
catalogo = {
    "Eletrônicos": {
        "Smartphone": (1200, 4000),
        "Notebook": (2500, 7000),
        "Tablet": (800, 2500),
        "Smartwatch": (300, 1500),
        "Fone de Ouvido": (80, 600),
        "Monitor": (600, 2500),
        "Câmera": (1200, 5000),
        "Impressora": (400, 1500)
    },
    "Alimentos": {
        "Arroz 5kg": (20, 35),
        "Feijão 1kg": (6, 12),
        "Chocolate": (4, 15),
        "Café 500g": (10, 25),
        "Macarrão 1kg": (5, 10),
        "Óleo de Soja 900ml": (6, 12),
        "Leite 1L": (4, 8),
        "Pão de Forma": (7, 15)
    },
    "Roupas": {
        "Camiseta": (40, 120),
        "Calça Jeans": (100, 250),
        "Tênis": (150, 600),
        "Jaqueta": (200, 800),
        "Boné": (30, 100),
        "Vestido": (120, 400),
        "Casaco": (180, 700),
        "Meia": (10, 40)
    },
    "Bebidas": {
        "Refrigerante 2L": (6, 12),
        "Cerveja Long Neck": (4, 10),
        "Vinho": (40, 200),
        "Água Mineral 1,5L": (2, 6),
        "Energético": (6, 15),
        "Suco 1L": (5, 12)
    },
    "Casa": {
        "Liquidificador": (120, 400),
        "Aspirador de Pó": (300, 1500),
        "Colchão": (600, 2500),
        "Panela de Pressão": (80, 300),
        "Jogo de Copos": (40, 120),
        "Sofá": (800, 5000)
    },
    "Beleza": {
        "Perfume": (100, 500),
        "Creme Facial": (50, 200),
        "Shampoo": (15, 60),
        "Maquiagem": (30, 200),
        "Hidratante": (20, 150),
        "Protetor Solar": (30, 120)
    },
    "Esportes": {
        "Bola de Futebol": (50, 200),
        "Bicicleta": (600, 5000),
        "Corda de Pular": (20, 60),
        "Halter": (80, 300),
        "Tênis de Corrida": (200, 900),
        "Skate": (150, 600),
        "Raquete de Tênis": (250, 800)
    },
    "Pets": {
        "Ração Cachorro 10kg": (80, 200),
        "Ração Gato 5kg": (50, 120),
        "Brinquedo para Cachorro": (15, 80),
        "Arranhador Gato": (80, 300),
        "Coleira": (20, 60),
        "Areia Higiênica": (30, 80)
    }
}

# -----------------------------
# Funções auxiliares
# -----------------------------
def gerar_datas(n):
    """Gera datas com sazonalidade."""
    datas = []
    meses = list(range(1, 13))
    pesos = [
        1, 1.2, 0.9, 0.8, 1.1, 1.3,
        1.0, 0.9, 1.1, 1.2, 1.8, 2.0
    ]
    for _ in range(n):
        mes = random.choices(meses, weights=pesos, k=1)[0]
        dia = random.randint(1, 28)
        datas.append(datetime(2023, mes, dia))
    return datas

def escolher_produto(data):
    """Escolhe produto ajustando pela sazonalidade."""
    mes = data.month
    categoria = random.choice(list(catalogo.keys()))

    if mes in [12, 1, 2]:
        categoria = random.choices(
            ["Bebidas", "Alimentos", "Eletrônicos", "Roupas"],
            weights=[0.4, 0.25, 0.2, 0.15],
            k=1
        )[0]
    elif mes in [5, 6]:
        categoria = random.choices(
            ["Roupas", "Alimentos", "Bebidas", "Eletrônicos"],
            weights=[0.4, 0.25, 0.2, 0.15],
            k=1
        )[0]
    elif mes == 11:
        categoria = random.choices(
            ["Eletrônicos", "Roupas", "Alimentos", "Bebidas"],
            weights=[0.5, 0.3, 0.1, 0.1],
            k=1
        )[0]

    produto = random.choice(list(catalogo[categoria].keys()))
    faixa = catalogo[categoria][produto]
    preco = round(np.random.uniform(faixa[0], faixa[1]), 2)
    return categoria, produto, preco

# -----------------------------
# Gerar registros
# -----------------------------
records = []
datas = gerar_datas(num_registros)

for i, data_venda in enumerate(datas, start=1):
    categoria, produto, preco = escolher_produto(data_venda)
    if categoria == "Eletrônicos":
        quantidade = random.randint(1, 2)
    elif categoria == "Roupas":
        quantidade = random.randint(1, 4)
    elif categoria == "Alimentos":
        quantidade = random.randint(1, 12)
    elif categoria == "Bebidas":
        quantidade = random.randint(1, 15)
    else:
        quantidade = random.randint(1, 6)

    records.append([i, data_venda, produto, categoria, quantidade, preco])

df = pd.DataFrame(records, columns=["ID", "Data", "Produto", "Categoria", "Quantidade", "Preco"])

# -----------------------------
# Imperfeições realistas
# -----------------------------
# Duplicatas (1%)
dupes = df.sample(frac=0.01, random_state=42)
df = pd.concat([df, dupes], ignore_index=True)

# Valores faltantes
df.loc[random.sample(range(len(df)), 157), "Preco"] = np.nan
df.loc[random.sample(range(len(df)), 209), "Produto"] = None
df.loc[random.sample(range(len(df)), 10), "Quantidade"] = np.nan

# Outliers de preço
outlier_idx = random.sample(range(len(df)), 33)
df.loc[outlier_idx, "Preco"] = [random.choice([10, 99999]) for _ in outlier_idx]

# Quantidades negativas (erros de sistema)
neg_idx = random.sample(range(len(df)), 15)
df.loc[neg_idx, "Quantidade"] = -abs(df.loc[neg_idx, "Quantidade"])

# Datas fora do período (2022 ou 2024)
date_idx = random.sample(range(len(df)), 341)
df.loc[date_idx, "Data"] = [datetime(random.choice([2022, 2024]), random.randint(1, 12), random.randint(1, 28)) for _ in date_idx]

# Strings bagunçadas no produto
typo_idx = random.sample(range(len(df)), 27)
df.loc[typo_idx, "Produto"] = df.loc[typo_idx, "Produto"].astype(str) + random.choice(["_err", "##", " (teste)"])

# Separador decimal errado em alguns preços
df["Preco"] = df["Preco"].astype(str)
sep_idx = random.sample(range(len(df)), 155)
df.loc[sep_idx, "Preco"] = df.loc[sep_idx, "Preco"].str.replace(".", ",", regex=False)

# -----------------------------
# Exportar
# -----------------------------
df.to_csv("data/data_raw.csv", index=False, encoding="utf-8-sig")

print("Dataset salvo em data/data_raw.csv")
print(df.head(15))
