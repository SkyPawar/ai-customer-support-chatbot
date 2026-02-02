from sqlalchemy import Column, Integer, Text, ForeignKey
from app.core.database import Base

class ConversationSummary(Base):
    __tablename__ = "conversation_summaries"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    summary = Column(Text)
