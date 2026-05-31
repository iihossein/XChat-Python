import os 
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN") 
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")
RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST")
AI_MODEL = os.getenv("AI_MODEL")
BALE_BASE_URL = os.getenv("BALE_BASE_URL")
RAPIDAPI_BASE_URL = os.getenv("RAPIDAPI_BASE_URL")