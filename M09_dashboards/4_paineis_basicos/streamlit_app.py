# Painel em Streamlit
# Para rodar: streamlit run app.py
# A cada interação do usuário, este script inteiro é executado de novo, de cima a baixo.

import pandas as pd
import plotly.express as px
import streamlit as st

df = pd.read_csv("diamonds.csv")

st.title("Diamantes")

# O valor escolhido no seletor é guardado na variável cut
cut = st.selectbox("Corte", df["cut"].unique())
df_cut = df[df["cut"] == cut]

st.metric("Quantidade de diamantes", len(df_cut))
st.metric("Preço médio (US$)", round(df_cut["price"].mean()))

fig = px.histogram(df_cut, x="price")
st.plotly_chart(fig)
