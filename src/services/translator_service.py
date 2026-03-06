import re

import requests, os
from numpy import full
import streamlit as st
from docx import Document
from utils.Config import Config

language_destination = 'pt-br'

def text_translator(text, target_language):
    try:
        path = '/translate'
        constructed_url = Config.ENDPOINT + path

        headers = {
        'Ocp-Apim-Subscription-Key': Config.SUBSCRIPTION_KEY,
        'Ocp-Apim-Subscription-Region': Config.LOCATION,
        'Content-type': 'application/json',
        'X-ClientTraceId': str(os.urandom(16))
        }
        
        body = [{
        'text': text
        }]

        params = {
        'api-version': '3.0',
        'from': 'en',
        'to': target_language
        }

        request = requests.post(constructed_url, params=params, headers=headers, json=body, timeout=(10, 60))
        request.raise_for_status()
        response = request.json()
        return response[0]["translations"][0]["text"]
    except Exception as e:
        st.error(f"Ocorreu um erro durante a tradução: {e}")
        return None

def document_translator(file):
    try:
        document = Document(file)
        full_text = []

        for paragraph in document.paragraphs:
            translated_text = text_translator(paragraph.text, language_destination)
            full_text.append(translated_text)

        translated_doc = Document()
        for line in full_text:
            translated_doc.add_paragraph(line)

        base_name, _ = os.path.splitext(file.name)
        path_translated = f"{base_name}_{language_destination}.docx"
        translated_doc.save(path_translated)
        return path_translated
    except Exception as e:
        st.error(f"Ocorreu um erro durante a tradução do documento: {e}")
        return None