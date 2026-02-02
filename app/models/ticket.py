from sqlalchemy import Column, Integer, Text, String
from app.core.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True)
    user_email = Column(String)
    issue = Column(Text)
    status = Column(String, default="OPEN")
