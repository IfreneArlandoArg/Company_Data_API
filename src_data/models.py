from pydantic import BaseModel, Field

class EmployeeCreate(BaseModel):
    firstName: str = Field(...)
    lastName: str = Field(...)
    position: str = Field(...)
    department: str = Field(...)
    email: str = Field(...)

class EmployeeUpdate(BaseModel):
    position: str = Field(None)
    department: str = Field(None)
    email: str = Field(None)

class DepartmentCreate(BaseModel):
    name: str = Field(...)
    manager: str = Field(...)

class DepartmentUpdate(BaseModel):
    name: str = Field(None)
    manager: str = Field(None)

class ProjectCreate(BaseModel):
    name: str = Field(...)
    department: str = Field(...)
    lead: str = Field(...)
    members: list[str] = Field(...)

class ProjectUpdate(BaseModel):
    name: str = Field(None)
    department: str = Field(None)
    lead: str = Field(None)
    members: list[str] = Field(None)

class LocationCreate(BaseModel):
    name: str = Field(...)
    address: str = Field(...)

class LocationUpdate(BaseModel):
    name: str = Field(None)
    address: str = Field(None)
