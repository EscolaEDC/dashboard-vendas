import streamlit as st
import mysql.connector
from mysql.connector import Error

#Conexão com o banco
def conectar():
    try:
        conexao = mysql.connector.connect(
            host='localhost', #seu servidor
            user='root', #seu usuário
            password='admin', #sua senha
            database='cadastro' #sua base de dados
        )
        return conexao
    except Error as e:
        st.error(f'Erro ao conectar a base de dados: {e}')
        return None

#Usar Streamlit

st.title('Cadastro de Clientes')

nome = st.text_input('Nome do Cliente')
endereco = st.text_input('Informe Endereço')
idade = st.text_input('Idade')
valor_pagamento = st.slider('Valor de Pagamento', 0, 500, 250)
sexo = st.selectbox('Sexo', ['Masculino', 'Feminino', 'Outros'])
documento = st.file_uploader('Fixar Documento', type = ['pdf', 'jpg', 'png'])
