from fastapi import APIRouter, Depends
from app.core.database import SessionLocal
from app.models.ticket import Ticket
from app.models.conversation import Conversation
from sqlalchemy.orm import Session
from app.services.ticket_service import get_all_tickets, update_ticket_status
from pydantic import BaseModel

router = APIRouter(prefix="/admin", tags=["Admin"])

class TicketStatusUpdate(BaseModel):
    status: str  # "open" or "closed"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/tickets")
def list_tickets(db: Session = Depends(get_db)):
    tickets = get_all_tickets(db)
    return [
        {
            "id": t.id,
            "user_id": t.user_id,
            "issue": t.issue,
            "status": t.status,
            "created_at": t.created_at
        }
        for t in tickets
    ]

@router.get("/conversations")
def get_conversations():
    db = SessionLocal()
    return db.query(Conversation).all()

@router.put("/tickets/{ticket_id}/status")
def change_ticket_status(
    ticket_id: int,
    payload: TicketStatusUpdate,
    db: Session = Depends(get_db)
):
    if payload.status not in ["open", "closed"]:
        return {"error": "Invalid status"}

    ticket = update_ticket_status(db, ticket_id, payload.status)
    if not ticket:
        return {"error": "Ticket not found"}

    return {
        "id": ticket.id,
        "status": ticket.status
    }