# -*- coding: utf-8 -*-
# App: Planilha Financeira Completa com Streamlit

import streamlit as st
import pandas as pd
import plotly.express as px
import datetime as dt
import io

# --------------------------
# Configurações da página
# --------------------------
st.set_page_config(page_title="💖 Planilha Financeira", page_icon="💅", layout="wide")

# CSS customizado (rosa fofinho)
st.markdown("""
    <style>
        .stApp {
            background-color: #ffe6f0;
            color: #660033;
            font-family: "Comic Sans MS", cursive, sans-serif;
        }
        h1, h2, h3, h4 {
            color: #cc0066;
        }
        .stButton>button {
            background-color: #ff4da6;
            color: white;
            border-radius: 12px;
            border: none;
            padding: 0.6em 1.2em;
            font-weight: bold;
        }
        .stButton>button:hover {
            background-color: #e60073;
            color: white;
        }
        .stDownloadButton>button {
            background-color: #ff66b2;
            color: white;
            border-radius: 12px;
            border: none;
            padding: 0.6em 1.2em;
            font-weight: bold;
        }
        .stDownloadButton>button:hover {
            background-color: #cc0066;
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

st.title("💖📊 Minha Planilha Financeira Charmosa")
st.write("✨ Um jeitinho fofo de organizar suas **entradas** e **saídas** com estilo 💅💖")

# --------------------------
# Constantes
# --------------------------
CATEGORIAS_PADRAO = [
    "🍔 Alimentação", 
    "🚌 Transporte", 
    "💊 Saúde", 
    "🎉 Lazer", 
    "📚 Educação", 
    "🛍️ Compras Online",   # <<< nova categoria
    "🌸 Outros"
]
FORMAS_PAGAMENTO = ["💳 Cartão de Crédito", "🏦 Débito", "💵 Dinheiro", "⚡ PIX"]

# --------------------------
# Inputs do usuário
# --------------------------
st.subheader("💌 Adicionar novo lançamento")
tipo_add = st.selectbox("✨ Tipo", ["🌸 Entrada", "💸 Saída"])
descricao_add = st.text_input("📝 Descrição")
valor_add = st.number_input("💰 Valor (R$)", min_value=0.0, step=1.0, format="%.2f")
categoria_add = st.selectbox("📂 Categoria", options=CATEGORIAS_PADRAO)
forma_pagamento_add = st.selectbox("💳 Forma de Pagamento", options=FORMAS_PAGAMENTO)

# --------------------------
# Botão para adicionar lançamento
# --------------------------
if st.button("💖 Adicionar lançamento"):
    if "df" not in st.session_state:
        st.session_state.df = pd.DataFrame(columns=["Data","Tipo","Descrição","Categoria","Forma de Pagamento","Valor"])
    novo_lancamento = pd.DataFrame([{
        "Data": dt.date.today(),
        "Tipo": tipo_add,
        "Descrição": descricao_add,
        "Categoria": categoria_add,
        "Forma de Pagamento": forma_pagamento_add,
        "Valor": valor_add
    }])
    st.session_state.df = pd.concat([st.session_state.df, novo_lancamento], ignore_index=True)
    st.success("🌸 Lançamento adicionado com sucesso! 💖")

# --------------------------
# Mostrar tabela e gráficos
# --------------------------
if "df" in st.session_state and not st.session_state.df.empty:
    st.subheader("📄 Meus Lançamentos 🌷")
    st.dataframe(st.session_state.df)

    # Gráfico Entradas x Saídas
    st.subheader("📊 Entradas vs Saídas 💕")
    fig = px.pie(
        st.session_state.df,
        names="Tipo",
        values="Valor",
        hole=0.4,
        title="✨ Proporção de Entradas e Saídas ✨",
        color_discrete_sequence=["#ff66b2","#ffb3d9"]
    )
    st.plotly_chart(fig)

    # Gráfico por Categoria
    st.subheader("📊 Gastos por Categoria 🌸")
    fig2 = px.pie(
        st.session_state.df,
        names="Categoria",
        values="Valor",
        hole=0.4,
        title="🌷 Distribuição por Categoria",
        color_discrete_sequence=px.colors.sequential.Pinkyl
    )
    st.plotly_chart(fig2)

    # Gráfico por Forma de Pagamento
    st.subheader("📊 Por Forma de Pagamento 💳")
    fig3 = px.pie(
        st.session_state.df,
        names="Forma de Pagamento",
        values="Valor",
        hole=0.4,
        title="💖 Distribuição por Forma de Pagamento",
        color_discrete_sequence=px.colors.sequential.Pinkyl
    )
    st.plotly_chart(fig3)

    # Saldo total
    saldo = st.session_state.df.apply(lambda row: row["Valor"] if "Entrada" in row["Tipo"] else -row["Valor"], axis=1).sum()
    st.metric("💎 Saldo Total", f"R$ {saldo:,.2f}")

    # --------------------------
    # Exportar para Excel
    # --------------------------
    st.subheader("📥 Exportar meus dados 💖")
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
        st.session_state.df.to_excel(writer, index=False, sheet_name="Lançamentos")
        writer.close()
    st.download_button(
        label="📊 Baixar planilha em Excel 🌸",
        data=buffer.getvalue(),
        file_name="planilha_financeira_fofa.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    # --------------------------
    # Excluir lançamentos (checkbox)
    # --------------------------
    st.subheader("❌ Excluir Lançamentos 💔")
    st.write("Marque os lançamentos que deseja excluir e clique no botão abaixo:")

    indices_excluir = []
    for i, row in st.session_state.df.iterrows():
        checkbox_label = f'{row["Data"]} | {row["Tipo"]} | {row["Descrição"]} | {row["Categoria"]} | {row["Forma de Pagamento"]} | 💰 R$ {row["Valor"]:.2f}'
        if st.checkbox(checkbox_label, key=f"del_{i}"):
            indices_excluir.append(i)

    if st.button("🗑️ Excluir selecionados"):
        if indices_excluir:
            st.session_state.df.drop(indices_excluir, inplace=True)
            st.session_state.df.reset_index(drop=True, inplace=True)
            st.success(f"💖 {len(indices_excluir)} lançamento(s) excluído(s) com sucesso!")




