from database import SessionLocal, DetectedChannel
from sqlalchemy import desc

def generate_report():
    session = SessionLocal()
    channels = session.query(DetectedChannel).order_by(desc(DetectedChannel.confidence_score)).all()
    
    if not channels:
        print("No suspicious channels detected yet.")
        return

    print(f"{'Category':<20} | {'Confidence':<10} | {'Channel Title':<30} | {'URL'}")
    print("-" * 100)
    
    for channel in channels:
        print(f"{channel.category:<20} | {channel.confidence_score:<10.2f} | {channel.title:<30} | {channel.url}")
        
    session.close()

if __name__ == "__main__":
    generate_report()
