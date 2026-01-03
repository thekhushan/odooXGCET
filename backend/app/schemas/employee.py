from pydantic import BaseModel
from uuid import UUID
from datetime import date, datetime
from typing import Optional



class EmployeeOut(BaseModel):
    id: UUID
    employee_code: Optional[str]
    full_name: str
    department: Optional[str]
    designation: Optional[str]
    joining_date: Optional[date]
    phone: Optional[str]
    address: Optional[str]
    profile_image_url: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class EmployeeCreate(BaseModel):
    user_id: UUID
    employee_code: Optional[str] = None
    full_name: str
    department: Optional[str] = None
    designation: Optional[str] = None
    joining_date: Optional[date] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    profile_image_url: Optional[str] = None


