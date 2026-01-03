from sqlalchemy.orm import Session
from app.models.user import User
import uuid


def get_or_create_user(db: Session, auth_user_id: str, email: str) -> User:
    user = (
        db.query(User)
        .filter(User.auth_user_id == uuid.UUID(auth_user_id))
        .first()
    )

    if user:
        return user

    new_user = User(
        auth_user_id=uuid.UUID(auth_user_id),
        email=email,
        role="employee"  # DEFAULT ROLE
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
