# db/models.py
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Profile(Base):
    __tablename__ = "profiles"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    role = Column(String)
    skills = Column(Text)
    #email = Column(Text)
    #education = Column(Enum)
    education_level = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True)
    user_id = Column(String)
    session_ID = Column(String)
    summary = Column(Text)
    messages = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)