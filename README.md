# Análises de Crimes Reais

Dashboard interativo desenvolvido para a disciplina de **Visualização de Dados**, utilizando **Python Dash**, **Pandas** e **Plotly**.

O projeto analisa registros de homicídios reportados nos Estados Unidos entre **1980 e 2014**, com foco em uma visualização objetiva e pragmática dos dados.

## Objetivo

O objetivo do projeto é transformar uma base extensa de dados criminais em visualizações simples e interativas, permitindo analisar:

* A evolução dos homicídios ao longo dos anos;
* As armas ou meios mais utilizados;
* A quantidade de casos resolvidos e não resolvidos.

## Tecnologias utilizadas

* Python
* Dash
* Pandas
* Plotly

## Estrutura do projeto

```text
PYTHON/
│
├── app.py
├── index.py
├── requirements.txt
│
├── data/
│   └── database.csv
│
├── pages/
│   └── home.py
│
└── utils/
    └── traducoes.py
```

## Visualizações

O dashboard possui três visualizações principais:

1. **Evolução dos homicídios por ano**
   Gráfico de linha que mostra a quantidade de homicídios ao longo do tempo.

2. **Top 10 armas/meios utilizados**
   Gráfico de barras horizontal que mostra os meios mais frequentes nos registros.

3. **Casos resolvidos x não resolvidos**
   Gráfico de barras que compara a quantidade de casos solucionados e não solucionados.

## Filtros

A aplicação permite filtrar os dados por:

* Estado;
* Ano inicial;
* Ano final.

## Como executar o projeto

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
python index.py
```

Acesse no navegador:

```text
http://127.0.0.1:8050/
```

## Base de dados

A base utilizada contém registros de homicídios nos Estados Unidos entre 1980 e 2014.

O arquivo CSV deve estar localizado em:

```text
data/database.csv
```

Pedro Victor Castro de Sousa
