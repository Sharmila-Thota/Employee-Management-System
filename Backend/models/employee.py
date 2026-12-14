
from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Employee(Base):
    __tablename__ = "employees"
    eid = Column(Integer, primary_key=True, index=True)
    ename = Column(String(50), nullable=False)
    edept = Column(String(50), nullable=False)
    esalary = Column(Numeric(10, 2), nullable=False)
    ephone = Column(String(15), nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    creator = relationship("User", back_populates="employees")
