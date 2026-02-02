from app.models.user import User

def get_or_create_user(db, email="demo@user.com"):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(email=email, password="demo")
        db.add(user)
        db.commit()
        db.refresh(user)
    return user
