# Relatório de Experimentos de Predição de Preços de Casas

## 1. Objetivo
um sistema de regressão para predição de valores de casas, utilizando o dataset `House Price Regression Dataset`.

## 2. Dataset
- **Arquivo:** `house_price_regression_dataset.csv` O Dataset foi obtido do seguinte endereço.
- **Link Dataset:** `https://www.kaggle.com/datasets/prokshitha/home-value-insights?resource=download&select=house_price_regression_dataset.csv`

- **Variável Resposta (Y):** `House_Price`
- **Variáveis Preditivas (X):** Square_Footage, Num_Bedrooms, Num_Bathrooms, Year_Built, Lot_Size, Garage_Size, Neighborhood_Quality

## 3. Análise de Dados (EDA)
Gráficos de dispersão mostrando a relação entre cada variável preditiva e a variável resposta (`House_Price`) foram gerados e salvos como arquivos PNG no diretório do projeto.

## 4. Pré-processamento de Dados
O dataset é composto majoritariamente por variáveis numéricas. A coluna `Neighborhood_Quality` (rating 1-10) foi tratada como ordinal/numérica. Não foi necessário realizar codificação de variáveis categóricas ou tratamento de valores nulos.

## 5. Treino e Avaliação de Modelos
Foram utilizados os seguintes modelos de regressão: **Regressão Linear** e **Random Forest**.
O treino e o teste foram executados **30 vezes** para avaliar o desempenho sob a média e o desvio padrão do erro, utilizando o **Mean Absolute Error (MAE)** como métrica de erro.

### Resultados da Avaliação (Mean Absolute Error - MAE)

| Modelo | Média MAE | Desvio Padrão MAE |
| :--- | :--- | :--- |
| Regressão Linear | 7838.42 | 271.49 |
| Random Forest | 17114.94 | 888.44 |

## 6. Modelo Selecionado e Exportação
O modelo com o menor erro médio (MAE) foi o **Regressão Linear**.
Este modelo foi treinado no dataset completo e exportado para o arquivo `modelo.joblib` utilizando a biblioteca `joblib`.

