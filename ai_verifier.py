import google.generativeai as genai
import json
from config import GEMINI_API_KEY, AI_MODEL_NAME

genai.configure(api_key=GEMINI_API_KEY)

class AIVerifier:
    def __init__(self):
        self.model = genai.GenerativeModel(AI_MODEL_NAME)
        
    def classify_channel(self, title, description, recent_video_titles):
        prompt = f"""
        Analyze the following YouTube channel metadata and classify it into one of these categories:
        1. UTTP: Harassment/spam groups (often with UTTP, AUTTP, UTTPTHDTC in title).
        2. Adult Content: Harmful adult/NSFW content, suggestive clickbait, or links to explicit sites.
        3. Financial Scam: Crypto scams, get-rich-quick, "earn money from home", or giveaway scams.
        4. Other: Safe or unrelated channels.

        Channel Title: {title}
        Description: {description}
        Recent Video Titles: {recent_video_titles}

        Return the result as a JSON object with:
        "category": (one of: "UTTP", "Adult Content", "Financial Scam", "Other")
        "confidence": (a score from 0 to 1)
        "reason": (a brief explanation)
        """
        
        try:
            response = self.model.generate_content(
                prompt, 
                generation_config=genai.GenerationConfig(response_mime_type="application/json")
            )
            result = json.loads(response.text)
            return result
        except Exception as e:
            print(f"AI Verification Error: {e}")
            return {"category": "Other", "confidence": 0, "reason": str(e)}
