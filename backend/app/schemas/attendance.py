from pydantic import BaseModel
from uuid import UUID
from datetime import date, time, datetime
from typing import Optional


class AttendanceOut(BaseModel):
    id: UUID
    user_id: UUID
    date: date
    check_in: Optional[time]
    check_out: Optional[time]
    status: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
