from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import date

from app.database import get_db
from app.dependencies import require_employee
from app.models.leave import Leave
from app.schemas.leave import LeaveApply

from typing import List
from app.schemas.leave import LeaveOut

from app.dependencies import require_hr
from app.schemas.leave import LeaveDecision


router = APIRouter(
    prefix="/leaves",
    tags=["Leaves"]
)


@router.post("/apply", status_code=status.HTTP_201_CREATED)
def apply_leave(
    data: LeaveApply,
    db: Session = Depends(get_db),
    current_user=Depends(require_employee())
):
    """
    Employee applies for leave
    """

    if data.start_date > data.end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date cannot be after end date"
        )

    # Check overlapping leaves
    overlapping = (
        db.query(Leave)
        .filter(
            Leave.user_id == current_user.id,
            Leave.start_date <= data.end_date,
            Leave.end_date >= data.start_date
        )
        .first()
    )

    if overlapping:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Leave already exists for selected date range"
        )

    leave = Leave(
        user_id=current_user.id,
        start_date=data.start_date,
        end_date=data.end_date,
        leave_type=data.leave_type,
        reason=data.reason,
        status="pending"
    )

    db.add(leave)
    db.commit()

    return {
        "message": "Leave applied successfully",
        "status": "pending"
    }


@router.get("/me", response_model=List[LeaveOut])
def my_leaves(
    db: Session = Depends(get_db),
    current_user=Depends(require_employee())
):
    """
    Employee views own leave requests
    """

    leaves = (
        db.query(Leave)
        .filter(Leave.user_id == current_user.id)
        .order_by(Leave.created_at.desc())
        .all()
    )

    return leaves


@router.post("/{leave_id}/decision")
def decide_leave(
    leave_id: str,
    data: LeaveDecision,
    db: Session = Depends(get_db),
    admin_user=Depends(require_hr())
):
    """
    HR/Admin approves or rejects a leave
    """

    if data.status not in ("approved", "rejected"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Status must be 'approved' or 'rejected'"
        )

    leave = db.query(Leave).filter(Leave.id == leave_id).first()

    if not leave:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave request not found"
        )

    if leave.status != "pending":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Leave already processed"
        )

    leave.status = data.status
    leave.admin_comment = data.admin_comment

    db.commit()

    return {
        "message": f"Leave {data.status} successfully"
    }
