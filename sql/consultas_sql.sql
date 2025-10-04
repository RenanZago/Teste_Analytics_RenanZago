-- Consultas SQL para a Parte 2 do teste de Analytics da Quod.

-- =============================================================================
-- Consulta 1: Vendas Totais por Produto (Faturamento)
-- =============================================================================
-- 1. Selecionamos as colunas 'Produto' e 'Categoria'.
-- 2. Calculamos o valor total da venda para cada linha multiplicando 'Quantidade' por 'Preco'.
-- 3. Usamos a função de agregação SUM() para somar esses totais para cada produto.
-- 4. Agrupamos os resultados por 'Produto' e 'Categoria' para garantir que a soma seja feita corretamente.
-- 5. Ordenamos o resultado final em ordem decrescente pelo valor total de vendas.

SELECT
    Produto,
    Categoria,
    SUM(Quantidade * Preco) AS Total_Vendas
FROM
    vendas -- (Assumindo que a tabela se chama 'vendas')
GROUP BY
    Produto,
    Categoria
ORDER BY
    Total_Vendas DESC;

-- =============================================================================
-- Consulta 2: Produtos com Menores Vendas em Junho (2023*) (Faturamento)
-- =============================================================================
-- 1. Filtramos os registros para incluir apenas as vendas realizadas no mês de junho de 2023.
--    (obs: O teste pede junho de 2024, mas o dataset simulado contém dados apenas de 2023, então alterei a consulta para 2023.
-- 2. Calculamos o total de vendas (SUM(Quantidade * Preco)) para cada produto dentro desse período filtrado.
-- 3. Agrupamos os resultados por produto.
-- 4. Ordenamos do menor para o maior total de vendas (ASC) para facilmente identificar os produtos que "venderam menos" no topo da lista. 

SELECT
    Produto,
    SUM(Quantidade * Preco) AS Total_Vendas_Junho
FROM
    vendas
WHERE
    STRFTIME('%Y-%m', Data) = '2023-06'
GROUP BY
    Produto
ORDER BY
    Total_Vendas_Junho ASC;

-- =============================================================================
-- Consulta 3: Produtos com Menores Vendas em Junho (Quantidade)
-- =============================================================================
-- Identifica os produtos com o menor número de unidades vendidas no mês de junho.
-- Esta consulta complementa a anterior, oferecendo uma visão sobre a quantidade absoluta.

SELECT
    Produto,
    SUM(Quantidade) AS Quantidade_Vendida_Junho
FROM
    vendas
WHERE
    STRFTIME('%Y-%m', Data) = '2023-06'
GROUP BY
    Produto
ORDER BY
    Quantidade_Vendida_Junho ASC;