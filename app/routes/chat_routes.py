from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.services.chat_service import handle_chat

from app.services.user_service import get_or_create_user

router = APIRouter(prefix="", tags=["Chat"])

class ChatRequest(BaseModel):
    message: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/chat")
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    user = get_or_create_user(db)   # real DB user
    reply = handle_chat(db, user, payload.message)
    return {"response": reply}
