
from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal


class EmployeeCreate(BaseModel):
    ename: str
    edept: str
    esalary: Decimal = Field(gt=0)
    ephone: str


class EmployeeUpdate(BaseModel):
    ename: str | None = None
    edept: str | None = None
    esalary: Decimal | None = Field(default=None, gt=0)
    ephone: str | None = None


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    eid: int
    ename: str
    edept: str
    esalary: Decimal
    ephone: str
    created_by: int
