# --------------------------
# CADASTRO DE CLIENTES (usando tabela já existente)
# --------------------------

import streamlit as st
import mysql.connector
from mysql.connector import Error

# --------------------------
# CONEXÃO COM O BANCO DE DADOS
# --------------------------

def conectar():
    try:
        conexao = mysql.connector.connect(
            host='localhost',        # ajuste conforme seu servidor
            user='root',             # seu usuário MySQL
            password='admin',    # sua senha MySQL
            database='cadastro_db'   # seu banco de dados
        )
        return conexao
    except Error as e:
        st.error(f'Erro ao conectar ao MySQL: {e}')
        return None


# --------------------------
# INTERFACE STREAMLIT
# --------------------------

st.title('Cadastro de Clientes')

# Campos
nome = st.text_input('Nome do Cliente')
endereco = st.text_input('Endereço')
idade = st.text_input('Idade')
valor_pagamento = st.slider('Valor de Pagamento', 0, 500, 100)
sexo = st.selectbox('Sexo', ['Masculino', 'Feminino', 'Outro'])
documento = st.file_uploader('Fixar Documento', type=['pdf', 'jpg', 'png'])


# --------------------------
# BOTÃO DE CADASTRAR
# --------------------------

if st.button('Cadastrar'):
    if nome and endereco and idade and sexo:
        conexao = conectar()
        if conexao:
            try:
                cursor = conexao.cursor()

                # Inserção (ajuste os nomes das colunas conforme sua tabela)
                sql = '''
                    INSERT INTO clientes (nome, endereco, idade, valor_pagamento, sexo, documento_nome)
                    VALUES (%s, %s, %s, %s, %s, %s)
                '''
                doc_nome = documento.name if documento else None
                valores = (nome, endereco, idade, valor_pagamento, sexo, doc_nome)
                
                cursor.execute(sql, valores)
                conexao.commit()

                st.success('✅ CLIENTE REGISTRADO COM SUCESSO!')

                # Exibir resumo
                st.write('**Nome:**', nome)
                st.write('**Endereço:**', endereco)
                st.write('**Idade:**', idade)
                st.write('**Valor do Pagamento:**', valor_pagamento)
                st.write('**Sexo:**', sexo)
                if documento:
                    st.write('**Documento Enviado:**', documento.name)

            except Error as e:
                st.error(f'Erro ao inserir dados: {e}')
            finally:
                cursor.close()
                conexao.close()
    else:
        st.warning('⚠️ Preencha todos os campos obrigatórios!')
