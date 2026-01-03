from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_employee
from app.models.payroll import Payroll
from app.schemas.payroll import PayrollOut
from app.dependencies import require_hr
from app.schemas.payroll import PayrollCreateUpdate

from typing import List


router = APIRouter(
    prefix="/payroll",
    tags=["Payroll"]
)


@router.get("/me", response_model=PayrollOut)
def my_payroll(
    db: Session = Depends(get_db),
    current_user=Depends(require_employee())
):
    """
    Employee views own payroll (read-only)
    """

    payroll = (
        db.query(Payroll)
        .filter(Payroll.user_id == current_user.id)
        .first()
    )

    if not payroll:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Payroll record not found"
        )

    return payroll


@router.post("/", status_code=status.HTTP_200_OK)
def create_or_update_payroll(
    data: PayrollCreateUpdate,
    db: Session = Depends(get_db),
    admin_user=Depends(require_hr())
):
    """
    Admin / HR creates or updates payroll
    """

    payroll = (
        db.query(Payroll)
        .filter(Payroll.user_id == data.user_id)
        .first()
    )

    net_salary = data.basic_salary + data.allowances - data.deductions

    if payroll:
        # Update existing payroll
        payroll.basic_salary = data.basic_salary
        payroll.allowances = data.allowances
        payroll.deductions = data.deductions
        payroll.net_salary = net_salary
    else:
        # Create new payroll
        payroll = Payroll(
            user_id=data.user_id,
            basic_salary=data.basic_salary,
            allowances=data.allowances,
            deductions=data.deductions,
            net_salary=net_salary
        )
        db.add(payroll)

    db.commit()

    return {
        "message": "Payroll saved successfully",
        "net_salary": net_salary
    }





@router.get("/", response_model=List[PayrollOut])
def all_payrolls(
    db: Session = Depends(get_db),
    admin_user=Depends(require_hr())
):
    """
    Admin / HR views all payrolls
    """

    return db.query(Payroll).all()
