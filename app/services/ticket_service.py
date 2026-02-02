from app.models.ticket import Ticket

def create_ticket(db, user_email, issue):
    ticket = Ticket(
        user_email=user_email,
        issue=issue,
        status="OPEN"
    )
    db.add(ticket)
    db.commit()
