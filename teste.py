import streamlit as st

#GRAFICO
st.header('Gráfico')
data = {'x': [1,2,3,4,5], 'y': [10, 23, 34, 40, 32]}
st.line_chart(data) #Criar um gráfico de linha

#CARREGAR ARQUIVO

st.header('Carregar Arquivo')

carregar = st.file_uploader('Escolha seu Arquivo', type = ['pdf', 'xlsx', 'txt', 'csv'])
if carregar:
    st.write('O seu Arquivo:', carregar.name)
