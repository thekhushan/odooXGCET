from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies import get_current_user
from app.database import get_db
from app.utils.user_service import get_or_create_user
from app.dependencies import require_admin
from fastapi import Depends


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.get("/me")
def me(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    auth_user_id = current_user.get("sub")
    email = current_user.get("email")

    user = get_or_create_user(db, auth_user_id, email)

    return {
        "id": str(user.id),
        "auth_user_id": str(user.auth_user_id),
        "email": user.email,
        "role": user.role
    }

@router.get("/admin-test")
def admin_test(admin_user=Depends(require_admin())):
    return {
        "message": "You are an admin",
        "user_id": str(admin_user.id),
        "role": admin_user.role
    }
