# Painel em Dash
# Para rodar: python app.py
# O layout é definido uma vez. Quando um Input muda, o Dash chama a função
# do callback e coloca o resultado nos Outputs.

import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

df = pd.read_csv("diamonds.csv")

app = Dash()

app.layout = html.Div([
    html.H1("Diamantes"),
    dcc.Dropdown(df["cut"].unique(), "Ideal", id="cut"),
    html.H3(id="numbers"),
    dcc.Graph(id="histogram"),
])

@app.callback(
    Output("numbers", "children"),
    Output("histogram", "figure"),
    Input("cut", "value"),
)
def update(cut):
    df_cut = df[df["cut"] == cut]
    mean_price = round(df_cut["price"].mean())
    text = f"{len(df_cut)} diamantes, preço médio de US$ {mean_price}"
    fig = px.histogram(df_cut, x="price")
    return text, fig


if __name__ == "__main__":
    app.run(debug=True)
