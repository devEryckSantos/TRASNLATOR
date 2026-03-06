from turtle import up
from services.translator_service import document_translator

import streamlit as st
import requests
from docx import Document

def configure_interface():
    st.title("Document Translator")
    st.write("Suba um arquivo .docx para traduzir seu conteúdo para português.")

    uploaded_file = st.file_uploader("Escolha um arquivo .docx.", type="docx")

    if uploaded_file is not None:
        tranlated_file = document_translator(uploaded_file)

        if tranlated_file:
            with open(tranlated_file, "rb") as file:
                st.download_button(
                    label="Download do arquivo traduzido",
                    data=file,
                    file_name=tranlated_file,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
        else:
            st.error("Não foi possível traduzir o documento. Por favor, tente novamente.")

if __name__ == "__main__":
    configure_interface()