import re

import streamlit as st

from services.azureoai_service import article_translator, extract_text_from_url
from services.translator_service import document_translator

def configure_interface():
    st.title("Document Translator")
    st.write("Traduza documentos .docx e artigos via URL para português.")

    st.subheader("Tradutor de Documento (.docx)")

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

    st.divider()
    st.subheader("Tradutor de Artigo (URL)")

    article_url = st.text_input(
        "Informe a URL do artigo para traduzir.",
        placeholder="https://exemplo.com/artigo"
    )

    if st.button("Traduzir artigo"):
        
        if article_url.strip():
            try:
                article_text = extract_text_from_url(article_url.strip())

                with st.spinner("Traduzindo conteúdo com Azure OpenAI..."):
                    translated_article = article_translator(article_text, "pt-br")
            except Exception as exc:
                st.error(f"Falha ao traduzir o artigo: {exc}")
                return None

            st.markdown(translated_article)
        else:
            st.error("Por favor, insira uma URL válida para tradução.")
            return None

if __name__ == "__main__":
    configure_interface()