import requests
from bs4 import BeautifulSoup
from langchain_openai.chat_models.azure import AzureChatOpenAI
from utils.Config import Config

def extract_text_from_url(url):

    response = requests.get(url)
    response.raise_for_status()

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
    
        for script_or_style in soup(["script", "style"]):
            script_or_style.decompose()
        texto = soup.get_text(separator=' ')

        #limpa o texto
        linhas = (line.strip() for line in texto.splitlines())
        parts = (phrase.strip() for line in linhas for phrase in line.split(" "))
        texto_limpo = '\n'.join(part for part in parts if part)
        return texto_limpo
    else:
        print(f"Erro ao acessar a URL: {response.status_code}")
        return None
    
    text = soup.get_text()
    return text

client = AzureChatOpenAI(
    azure_endpoint=Config.AZURE_OPENAI_ENDPOINT,
    api_key=Config.AZURE_OPENAI_KEY,
    api_version=Config.API_VERSION,
    deployment_name=Config.DEPLOYMENT_NAME,
    max_retries=0,
)

def article_translator(text, lang):
    messages = [
        ("system","Você atua como tradutor de texto"),
        ("user",f"traduza o {text} para o idioma {lang} e responda em markdown")
    ]

    response = client.invoke(messages)
    return response.content


