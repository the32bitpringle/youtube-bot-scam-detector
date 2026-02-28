from sqlalchemy import create_engine, Column, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import DATABASE_URL

Base = declarative_base()

class DetectedChannel(Base):
    __tablename__ = 'channels'
    
    channel_id = Column(String, primary_key=True)
    title = Column(String)
    url = Column(String)
    description = Column(Text)
    category = Column(String) # UTTP, Adult Content, Financial Scam, Other
    confidence_score = Column(Float)
    detected_at = Column(DateTime, default=datetime.utcnow)
    recent_video_titles = Column(Text)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def save_channel(session, data):
    existing = session.query(DetectedChannel).filter(DetectedChannel.channel_id == data['channel_id']).first()
    if existing:
        existing.category = data['category']
        existing.confidence_score = data['confidence_score']
        existing.recent_video_titles = data['recent_video_titles']
        existing.detected_at = datetime.utcnow()
    else:
        new_channel = DetectedChannel(**data)
        session.add(new_channel)
    session.commit()
