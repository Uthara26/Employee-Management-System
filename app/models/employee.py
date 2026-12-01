from pydantic import BaseModel, ConfigDict, Field


class EmployeeBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=2, max_length=100)
    age: int = Field(ge=18, le=100)
    salary: float = Field(gt=0)
    designation: str = Field(min_length=2, max_length=100)


class EmployeeCreate(EmployeeBase):
    id: int = Field(ge=0)


class EmployeeUpdate(EmployeeBase):
    pass


class Employee(EmployeeBase):
    id: int
