from sqlalchemy import Column, Numeric, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base
import uuid

Base = declarative_base()


class Payroll(Base):
    __tablename__ = "payroll"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False)
    basic_salary = Column(Numeric, nullable=False)
    allowances = Column(Numeric, default=0)
    deductions = Column(Numeric, default=0)
    net_salary = Column(Numeric)
    updated_at = Column(DateTime(timezone=True), server_default=func.now())
