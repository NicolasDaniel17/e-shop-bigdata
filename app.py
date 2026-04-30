import streamlit as st
from pymongo import MongoClient
import pandas as pd

client = MongoClient("mongodb://mongodb:27017/")
db = client["eshop"]

clientes = db["clientes"]
pedidos = db["pedidos"]

st.title("E-Shop Brasil - Sistema de Gestão")

menu = st.sidebar.selectbox("Menu", ["Clientes", "Pedidos"])

# ---------------- CLIENTES ----------------
if menu == "Clientes":
    st.header("Cadastro de Clientes")

    nome = st.text_input("Nome")
    email = st.text_input("Email")

    if st.button("Cadastrar Cliente"):
        clientes.insert_one({"nome": nome, "email": email})
        st.success("Cliente cadastrado!")

    st.subheader("Lista de Clientes")
    dados = list(clientes.find())
    if dados:
        df = pd.DataFrame(dados)
        st.dataframe(df)

# ---------------- PEDIDOS ----------------
if menu == "Pedidos":
    st.header("Cadastro de Pedidos")

    cliente = st.text_input("Nome do Cliente")
    produto = st.text_input("Produto")
    valor = st.number_input("Valor")

    if st.button("Registrar Pedido"):
        pedidos.insert_one({
            "cliente": cliente,
            "produto": produto,
            "valor": valor
        })
        st.success("Pedido registrado!")

    st.subheader("Lista de Pedidos")
    dados = list(pedidos.find())
    if dados:
        df = pd.DataFrame(dados)
        st.dataframe(df)