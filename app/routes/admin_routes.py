from fastapi import APIRouter
from app.core.database import SessionLocal
from app.models.ticket import Ticket
from app.models.conversation import Conversation

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/tickets")
def get_tickets():
    db = SessionLocal()
    return db.query(Ticket).all()

@router.get("/conversations")
def get_conversations():
    db = SessionLocal()
    return db.query(Conversation).all()
