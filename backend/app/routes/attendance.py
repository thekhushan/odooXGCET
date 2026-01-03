from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date, datetime

from app.database import get_db
from app.dependencies import require_employee
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceOut


router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


@router.post("/check-in", status_code=status.HTTP_201_CREATED)
def check_in(
    db: Session = Depends(get_db),
    current_user=Depends(require_employee())
):
    """
    Employee daily check-in
    """

    today = date.today()

    # Check if already checked in today
    existing = (
        db.query(Attendance)
        .filter(
            Attendance.user_id == current_user.id,
            Attendance.date == today
        )
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Already checked in for today"
        )

    attendance = Attendance(
        user_id=current_user.id,
        date=today,
        check_in=datetime.now().time(),
        status="present"
    )

    db.add(attendance)
    db.commit()

    return {
        "message": "Check-in successful",
        "date": today,
        "check_in": attendance.check_in
    }



@router.post("/check-out")
def check_out(
    db: Session = Depends(get_db),
    current_user=Depends(require_employee())
):
    """
    Employee daily check-out
    """

    today = date.today()

    attendance = (
        db.query(Attendance)
        .filter(
            Attendance.user_id == current_user.id,
            Attendance.date == today
        )
        .first()
    )

    if not attendance:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You have not checked in today"
        )

    if attendance.check_out is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Already checked out for today"
        )

    attendance.check_out = datetime.now().time()
    db.commit()

    return {
        "message": "Check-out successful",
        "date": today,
        "check_out": attendance.check_out
    }


@router.get("/me", response_model=list[AttendanceOut])
def my_attendance(
    db: Session = Depends(get_db),
    current_user=Depends(require_employee())
):
    """
    View own attendance records
    """

    records = (
        db.query(Attendance)
        .filter(Attendance.user_id == current_user.id)
        .order_by(Attendance.date.desc())
        .all()
    )

    return records
