import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

SEARCH_QUERIES = [
    "UTTP",
    "AUTTP",
    "UTTPTHDTC",
    "Free Crypto Giveaway",
    "Get rich quick crypto",
    "Elon Musk Bitcoin",
    "Easy passive income 2024",
    "Watch video earn money scam",
    "Adult Dating App Free",
    "Hot girls webcam scam",
    "NSFW links in description",
]

DATABASE_URL = 'sqlite:///detected_channels.db'
AI_MODEL_NAME = 'gemini-1.5-flash'
CONFIDENCE_THRESHOLD = 0.7
MAX_SEARCH_RESULTS = 50
