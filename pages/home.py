import dash
from dash import html, dcc, Input, Output, callback

import pandas as pd
import plotly.express as px

from utils.traducoes import TRADUCAO_ARMAS, TRADUCAO_RESOLUCAO

dash.register_page(__name__, path="/")

df = pd.read_csv("data/database.csv.gz", low_memory=False)

# limpezinha dos nomes das colunas
df.columns = df.columns.str.strip()

# removee  linhas sem os dados principais usados no dashboard
df = df.dropna(subset=["Year", "State", "Weapon", "Crime Solved"])

# ano numerico
df["Year"] = df["Year"].astype(int)

# cria colunas traduzidas apenas para exibição nos gráficos
df["Weapon Traduzida"] = df["Weapon"].replace(TRADUCAO_ARMAS)
df["Crime Solved Traduzido"] = df["Crime Solved"].replace(TRADUCAO_RESOLUCAO)

# Listas usadas nos filtros
anos = sorted(df["Year"].unique())
estados = sorted(df["State"].unique())


# Layout da página home
layout = html.Div(
    children=[

        # Filtros
        html.Div(
            style={
                "display": "flex",
                "gap": "20px",
                "marginBottom": "30px"
            },
            children=[

                html.Div(
                    style={"width": "33%"},
                    children=[
                        html.Label("Estado"),
                        dcc.Dropdown(
                            id="filtro_estado",
                            options=[{"label": "Todos", "value": "Todos"}] +
                                    [{"label": estado, "value": estado} for estado in estados],
                            value="Todos",
                            clearable=False
                        )
                    ]
                ),

                html.Div(
                    style={"width": "33%"},
                    children=[
                        html.Label("Ano inicial"),
                        dcc.Dropdown(
                            id="filtro_ano_inicial",
                            options=[{"label": ano, "value": ano} for ano in anos],
                            value=min(anos),
                            clearable=False
                        )
                    ]
                ),

                html.Div(
                    style={"width": "33%"},
                    children=[
                        html.Label("Ano final"),
                        dcc.Dropdown(
                            id="filtro_ano_final",
                            options=[{"label": ano, "value": ano} for ano in anos],
                            value=max(anos),
                            clearable=False
                        )
                    ]
                )
            ]
        ),

        # Visualização 1
        dcc.Graph(id="grafico_linha"),

        # Visualizações 2 e 3
        html.Div(
            style={
                "display": "flex",
                "gap": "20px"
            },
            children=[

                html.Div(
                    style={"width": "50%"},
                    children=[
                        dcc.Graph(id="grafico_armas")
                    ]
                ),

                html.Div(
                    style={"width": "50%"},
                    children=[
                        dcc.Graph(id="grafico_resolucao")
                    ]
                )
            ]
        )
    ]
)


# Callback que atualiza as 3 visualizações
@callback(
    Output("grafico_linha", "figure"),
    Output("grafico_armas", "figure"),
    Output("grafico_resolucao", "figure"),
    Input("filtro_estado", "value"),
    Input("filtro_ano_inicial", "value"),
    Input("filtro_ano_final", "value")
)
def atualizar_graficos(estado, ano_inicial, ano_final):

    # Filtra por ano
    df_filtrado = df[
        (df["Year"] >= ano_inicial) &
        (df["Year"] <= ano_final)
    ]

    # Filtra por estado, se não for "Todos"
    if estado != "Todos":
        df_filtrado = df_filtrado[df_filtrado["State"] == estado]

    # Gráfico 1: evolução anual dos homicídios
    dados_ano = (
        df_filtrado
        .groupby("Year")
        .size()
        .reset_index(name="Quantidade")
    )

    fig_linha = px.line(
        dados_ano,
        x="Year",
        y="Quantidade",
        markers=True,
        title="Evolução dos homicídios por ano",
        labels={
            "Year": "Ano",
            "Quantidade": "Número de casos"
        }
    )

    # Gráfico 2: armas mais utilizadas
    dados_armas = (
        df_filtrado[df_filtrado["Weapon"] != "Unknown"]["Weapon Traduzida"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    dados_armas.columns = ["Arma", "Quantidade"]

    fig_armas = px.bar(
        dados_armas,
        x="Quantidade",
        y="Arma",
        orientation="h",
        text="Quantidade",
        title="Top 10 armas/meios utilizados",
        labels={
            "Quantidade": "Número de casos",
            "Arma": "Arma/meio"
        }
    )

    fig_armas.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    # Gráfico 3: casos resolvidos x não resolvidos
    dados_resolucao = (
        df_filtrado["Crime Solved Traduzido"]
        .value_counts()
        .reset_index()
    )

    dados_resolucao.columns = ["Status", "Quantidade"]

    fig_resolucao = px.bar(
        dados_resolucao,
        x="Status",
        y="Quantidade",
        text="Quantidade",
        title="Casos resolvidos x não resolvidos",
        labels={
            "Status": "Status do caso",
            "Quantidade": "Número de casos"
        }
    )

    # Padroniza o visual dos gráficos
    for fig in [fig_linha, fig_armas, fig_resolucao]:
        fig.update_layout(
            template="plotly_white",
            paper_bgcolor="white",
            plot_bgcolor="white",
            font_color="#2c3e50"
        )

    return fig_linha, fig_armas, fig_resolucao