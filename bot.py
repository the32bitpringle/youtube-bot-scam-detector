from googleapiclient.discovery import build
from config import YOUTUBE_API_KEY, SEARCH_QUERIES, MAX_SEARCH_RESULTS, CONFIDENCE_THRESHOLD
from ai_verifier import AIVerifier
from database import SessionLocal, init_db, save_channel
import json

class YouTubeBot:
    def __init__(self):
        self.youtube = build('youtube', 'v3', developerKey=YOUTUBE_API_KEY)
        self.verifier = AIVerifier()
        self.session = SessionLocal()
        init_db()

    def search_channels(self, query):
        print(f"Searching for query: {query}")
        request = self.youtube.search().list(
            q=query, type='channel', part='snippet', maxResults=MAX_SEARCH_RESULTS)
        response = request.execute()
        return response.get('items', [])

    def get_channel_recent_videos(self, channel_id):
        request = self.youtube.search().list(
            channelId=channel_id, type='video', part='snippet', order='date', maxResults=5)
        response = request.execute()
        return [item['snippet']['title'] for item in response.get('items', [])]

    def process_channel(self, channel_snippet):
        channel_id = channel_snippet['channelId']
        title = channel_snippet['title']
        description = channel_snippet['description']
        
        print(f"Verifying channel: {title} ({channel_id})")
        recent_video_titles = self.get_channel_recent_videos(channel_id)
        
        verification = self.verifier.classify_channel(title, description, recent_video_titles)
        
        if verification['category'] != "Other" and verification['confidence'] >= CONFIDENCE_THRESHOLD:
            channel_data = {
                'channel_id': channel_id,
                'title': title,
                'url': f'https://www.youtube.com/channel/{channel_id}',
                'description': description,
                'category': verification['category'],
                'confidence_score': verification['confidence'],
                'recent_video_titles': json.dumps(recent_video_titles)
            }
            save_channel(self.session, channel_data)
            print(f"!!! DETECTED: {title} ({verification['category']} - {verification['confidence']})")
        else:
            print(f"Skipping: {title} ({verification['category']} - {verification['confidence']})")

    def run(self):
        for query in SEARCH_QUERIES:
            items = self.search_channels(query)
            for item in items:
                self.process_channel(item['snippet'])
        self.session.close()

if __name__ == "__main__":
    bot = YouTubeBot()
    bot.run()
