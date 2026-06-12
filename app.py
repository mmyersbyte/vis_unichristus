from dash import Dash

# inicia a aplicação com o Dash usando suporte a múltiplas páginas
app = Dash(
    __name__,
    use_pages=True,
    suppress_callback_exceptions=True
)

# deploy
server = app.server

