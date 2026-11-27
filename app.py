from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

dados = r"H:\prova_python(07)\dados_transporte_bh.csv"

tabela = pd.read_csv(
    dados,
    sep=";",
    decimal=".",
    encoding="utf-8-sig",
)

st.sidebar.header("Filtros")
selecionados = st.sidebar.multiselect(
    "Selecione",
    options=["Tabela", "Grafico"],
    default=["Tabela", "Grafico"],
)

st.title("Dados de transporte em Belo Horizonte")
st.header("Tabela")
st.subheader("Fonte: https://dados.pbh.gov.br/.")

st.dataframe(tabela, use_container_width=True, hide_index=True)