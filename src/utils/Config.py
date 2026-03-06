import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SUBSCRIPTION_KEY = os.getenv("SUBSCRIPTION_KEY")
    ENDPOINT = os.getenv("ENDPOINT")
    LOCATION = os.getenv("LOCATION")