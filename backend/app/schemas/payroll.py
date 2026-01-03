from pydantic import BaseModel
from uuid import UUID
from datetime import datetime



class PayrollOut(BaseModel):
    id: UUID
    basic_salary: float
    allowances: float
    deductions: float
    net_salary: float
    updated_at: datetime

    class Config:
        from_attributes = True





class PayrollCreateUpdate(BaseModel):
    user_id: UUID
    basic_salary: float
    allowances: float = 0
    deductions: float = 0
