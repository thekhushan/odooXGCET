from pydantic import BaseModel
from datetime import date
from typing import Optional
from uuid import UUID
from datetime import datetime


class LeaveApply(BaseModel):
    start_date: date
    end_date: date
    leave_type: str  # paid, sick, unpaid
    reason: Optional[str] = None




class LeaveOut(BaseModel):
    id: UUID
    start_date: date
    end_date: date
    leave_type: str
    reason: Optional[str]
    status: str
    admin_comment: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class LeaveDecision(BaseModel):
    status: str  # approved or rejected
    admin_comment: Optional[str]


