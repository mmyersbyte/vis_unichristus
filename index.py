
from dash import html, page_container
from app import app
app.layout = html.Div(
    style={
        "fontFamily": "Arial",
        "backgroundColor": "#f4f4f4",
        "padding": "30px"
    },
    children=[

        html.H1(
            "Análises de crimes reais",
            style={
                "textAlign": "center",
                "color": "#2c3e50"
            }
        ),

        html.P(
            "Análise de homicídios nos EUA entre 1980 até 2014...",
            style={
                "textAlign": "center",
                "fontSize": "18px"
            }
        ),

        # Aqui o Dash carrega a página atual
        page_container
    ]
)


# Executa o app
if __name__ == "__main__":
    app.run(debug=True)