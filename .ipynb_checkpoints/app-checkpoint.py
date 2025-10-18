{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "ce3f73fb-ce71-4366-a184-2053e356adb7",
   "metadata": {},
   "outputs": [],
   "source": [
    "from streamlit_jupyter import StreamlitPatcher\n",
    "StreamlitPatcher().jupyter()\n",
    "import streamlit as st"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "d01f042d-5dc9-4752-8a8f-6dd8ab67940c",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st\n",
    "import time\n",
    "\n",
    "# Título e texto\n",
    "st.title('Aprendendo Streamlit')\n",
    "st.write('Aprender Python é muito legal :)')\n",
    "\n",
    "# Entrada de texto\n",
    "st.header('Input texto')\n",
    "input_text = st.text_input('Digite aqui por gentileza')\n",
    "if input_text:\n",
    "    st.write('Você digitou:', input_text)\n",
    "\n",
    "# Slider\n",
    "st.header('Slider')\n",
    "slider_value = st.slider('Escolha um valor', 0, 100, 50)\n",
    "st.write('Opção escolhida:', slider_value)\n",
    "\n",
    "# Selectbox\n",
    "st.header('Seleção')\n",
    "selected_option = st.selectbox('Selecione uma opção', ['Opção 1', 'Opção 2', 'Opção 3'])\n",
    "if selected_option:\n",
    "    st.write('Opção selecionada:', selected_option)\n",
    "\n",
    "# Checkbox\n",
    "st.header('Checkbox')\n",
    "checkbox_state = st.checkbox('Marque para ativar')\n",
    "st.write('Checkbox ativado:', checkbox_state)\n",
    "\n",
    "# Botão\n",
    "st.header('Botão')\n",
    "if st.button('Clique aqui'):\n",
    "    st.write('Você clicou no botão!')\n",
    "\n",
    "# Loading / Spinner\n",
    "st.header('Loading')\n",
    "with st.spinner('Carregando...'):\n",
    "    time.sleep(2)\n",
    "st.success('Carregado com sucesso!')\n",
    "\n",
    "# Upload de arquivo\n",
    "st.header('Upload de arquivo')\n",
    "upload_file = st.file_uploader('Escolha um arquivo', type=['pdf', 'xlsx', 'csv'])\n",
    "if upload_file:\n",
    "    st.write('Nome do Arquivo:', upload_file.name)\n",
    "\n",
    "# Gráfico\n",
    "st.header('Gráfico')\n",
    "data = {'x': [1,2,3,4,5], 'y':[10, 20, 15, 22, 30]}\n",
    "st.line_chart(data)"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
