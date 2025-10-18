# Salva todo o código abaixo dentro de um arquivo chamado 'app.py'

import streamlit as st  # Importa a biblioteca Streamlit (para criar o dashboard)
import time  # Importa o módulo 'time' para usar a função sleep (pausa)

# --------------------------
# TÍTULO E TEXTO INICIAL
# --------------------------
st.title('Aprendendo Streamlit')  # Exibe o título principal da página
st.write('Aprender Python é muito legal :)')  # Exibe um texto simples na tela

# --------------------------
# INPUT DE TEXTO
# --------------------------
st.header('Input texto')  # Cria um subtítulo
input_text = st.text_input('Digite aqui por gentileza')  # Cria uma caixa de texto para o usuário digitar
if input_text:  # Se o usuário digitou algo
    st.write('Você digitou:', input_text)  # Mostra o texto digitado na tela

# --------------------------
# SLIDER (SELETOR DE VALOR)
# --------------------------
st.header('Slider')  # Cria um subtítulo
slider_value = st.slider('Escolha um valor', 0, 100, 50)  # Cria um slider de 0 a 100, começando no valor 50
st.write('Opção escolhida:', slider_value)  # Mostra o valor escolhido pelo usuário

# --------------------------
# SELEÇÃO (SELECTBOX)
# --------------------------
st.header('Seleção')  # Cria um subtítulo
selected_option = st.selectbox('Selecione uma opção', ['Opção 1', 'Opção 2', 'Opção 3'])  # Cria um menu de seleção
if selected_option:  # Se o usuário selecionou algo
    st.write('Opção selecionada:', selected_option)  # Mostra a opção escolhida

# --------------------------
# CHECKBOX
# --------------------------
st.header('Checkbox')  # Cria um subtítulo
checkbox_state = st.checkbox('Marque para ativar')  # Cria um checkbox
st.write('Checkbox ativado:', checkbox_state)  # Mostra True (marcado) ou False (desmarcado)

# --------------------------
# BOTÃO
# --------------------------
st.header('Botão')  # Cria um subtítulo
if st.button('Clique aqui'):  # Cria um botão, e o código dentro do "if" executa quando ele é clicado
    st.write('Você clicou no botão!')  # Mostra mensagem quando o botão é clicado

# --------------------------
# SPINNER (ANIMAÇÃO DE CARREGAMENTO)
# --------------------------
st.header('Loading')  # Cria um subtítulo
with st.spinner('Carregando...'):  # Mostra uma animação de carregamento
    time.sleep(2)  # Pausa a execução por 2 segundos (simula um processamento)
st.success('Carregado com sucesso!')  # Mostra uma mensagem de sucesso após o carregamento

# --------------------------
# UPLOAD DE ARQUIVO
# --------------------------
st.header('Upload de arquivo')  # Cria um subtítulo
upload_file = st.file_uploader('Escolha um arquivo', type=['pdf', 'xlsx', 'csv'])  # Cria um campo para enviar arquivos
if upload_file:  # Se o usuário enviou um arquivo
    st.write('Nome do Arquivo:', upload_file.name)  # Mostra o nome do arquivo enviado

# --------------------------
# GRÁFICO
# --------------------------
st.header('Gráfico')  # Cria um subtítulo
data = {'x': [1, 2, 3, 4, 5], 'y': [10, 20, 15, 22, 30]}  # Dicionário com dados de exemplo
st.line_chart(data)  # Cria um gráfico de linha com os dados
