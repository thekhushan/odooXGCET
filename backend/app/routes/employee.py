from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_employee
from app.models.employee import Employee
from app.schemas.employee import EmployeeOut
from app.dependencies import require_hr
from app.schemas.employee import EmployeeCreate


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.get("/me", response_model=EmployeeOut)
def get_my_profile(
    current_user=Depends(require_employee()),
    db: Session = Depends(get_db)
):
    """
    Get the logged-in employee's profile
    """

    employee = (
        db.query(Employee)
        .filter(Employee.user_id == current_user.id)
        .first()
    )

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee profile not found"
        )

    return employee


@router.post("/", response_model=EmployeeOut, status_code=status.HTTP_201_CREATED)
def create_employee(
    data: EmployeeCreate,
    db: Session = Depends(get_db),
    admin_user=Depends(require_hr())
):
    """
    Create an employee profile (Admin / HR only)
    """

    # Check if employee already exists
    existing = (
        db.query(Employee)
        .filter(Employee.user_id == data.user_id)
        .first()
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Employee profile already exists"
        )

    employee = Employee(
        user_id=data.user_id,
        employee_code=data.employee_code,
        full_name=data.full_name,
        department=data.department,
        designation=data.designation,
        joining_date=data.joining_date,
        phone=data.phone,
        address=data.address,
        profile_image_url=data.profile_image_url,
    )

    db.add(employee)
    db.commit()
    db.refresh(employee)

    return employee
