from app.core.database import engine, Base
from app.models.user import User
from app.models.conversation import Conversation
from app.models.ticket import Ticket

Base.metadata.create_all(bind=engine)

print("Tables created successfully")
