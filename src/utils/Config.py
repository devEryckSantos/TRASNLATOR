import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SUBSCRIPTION_KEY = os.getenv("SUBSCRIPTION_KEY")
    ENDPOINT = os.getenv("ENDPOINT")
    LOCATION = os.getenv("LOCATION")
    
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
    API_VERSION = os.getenv("API_VERSION")
    DEPLOYMENT_NAME = os.getenv("DEPLOYMENT_NAME")

