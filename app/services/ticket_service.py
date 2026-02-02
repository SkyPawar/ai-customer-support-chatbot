from app.models.ticket import Ticket

def create_ticket(db, user_id, issue):
    ticket = Ticket(
        user_id=user_id,
        issue=issue
    )
    db.add(ticket)
    db.commit()
    return ticket

def get_all_tickets(db):
    return db.query(Ticket).order_by(Ticket.created_at.desc()).all()

def update_ticket_status(db, ticket_id: int, status: str):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()
    if not ticket:
        return None

    ticket.status = status
    db.commit()
    db.refresh(ticket)
    return ticket