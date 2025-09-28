from fastapi import APIRouter, status, Depends, HTTPException
import uuid
from src_data.models import (
    EmployeeCreate, EmployeeUpdate,
    DepartmentCreate, DepartmentUpdate,
    ProjectCreate, ProjectUpdate,
    LocationCreate, LocationUpdate
)
from src_data.company_data import json_Company_Data, load_company_data, save_company_data
from src_data.auth import get_current_user

router = APIRouter()



@router.get("/Employees", dependencies=[Depends(get_current_user)])
def read_root():
    data = load_company_data()
    return data.get("employees")



@router.get("/Employees/{emp_id}", dependencies=[Depends(get_current_user)])
def get_employee_by_id(emp_id: str):
    data = load_company_data()
    for emp in data.get("employees", []):
        if emp["id"] == emp_id:
            return emp
    return {"detail": "Employee not found"}, status.HTTP_404_NOT_FOUND


@router.post("/Employees", status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_employee(employee: EmployeeCreate):
    data = load_company_data()
    new_id = f"EMP{str(uuid.uuid4())[:8].upper()}"
    new_emp = employee.dict()
    new_emp["id"] = new_id
    data["employees"].append(new_emp)
    save_company_data(data)
    return new_emp

@router.put("/Employees/{emp_id}", dependencies=[Depends(get_current_user)])
def update_employee(emp_id: str, update: EmployeeUpdate):
    data = load_company_data()
    for emp in data["employees"]:
        if emp["id"] == emp_id:
            for field, value in update.dict(exclude_unset=True).items():
                emp[field] = value
            save_company_data(data)
            return emp
    raise HTTPException(status_code=404, detail="Employee not found")



@router.get("/Departments", status_code=status.HTTP_200_OK, dependencies=[Depends(get_current_user)])
def get_departments():
    data = load_company_data()
    return data.get("departments")



@router.get("/Departments/{dept_id}", dependencies=[Depends(get_current_user)])
def get_department_by_id(dept_id: str):
    data = load_company_data()
    for dept in data.get("departments", []):
        if dept["id"] == dept_id:
            return dept
    return {"detail": "Department not found"}, status.HTTP_404_NOT_FOUND


@router.post("/Departments", status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_department(department: DepartmentCreate):
    data = load_company_data()
    new_id = f"DEPT{str(uuid.uuid4())[:8].upper()}"
    new_dept = department.dict()
    new_dept["id"] = new_id
    data["departments"].append(new_dept)
    save_company_data(data)
    return new_dept


@router.put("/Departments/{dept_id}", dependencies=[Depends(get_current_user)])
def update_department(dept_id: str, update: DepartmentUpdate):
    data = load_company_data()
    for dept in data["departments"]:
        if dept["id"] == dept_id:
            for field, value in update.dict(exclude_unset=True).items():
                dept[field] = value
            save_company_data(data)
            return dept
    raise HTTPException(status_code=404, detail="Department not found")



@router.get("/Projects", status_code=status.HTTP_200_OK, dependencies=[Depends(get_current_user)])
def get_projects():
    data = load_company_data()
    return data.get("projects")



@router.get("/Projects/{proj_id}", dependencies=[Depends(get_current_user)])
def get_project_by_id(proj_id: str):
    data = load_company_data()
    for proj in data.get("projects", []):
        if proj["id"] == proj_id:
            return proj
    return {"detail": "Project not found"}, status.HTTP_404_NOT_FOUND


@router.post("/Projects", status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_project(project: ProjectCreate):
    data = load_company_data()
    new_id = f"PROJ{str(uuid.uuid4())[:8].upper()}"
    new_proj = project.dict()
    new_proj["id"] = new_id
    data["projects"].append(new_proj)
    save_company_data(data)
    return new_proj


@router.put("/Projects/{proj_id}", dependencies=[Depends(get_current_user)])
def update_project(proj_id: str, update: ProjectUpdate):
    data = load_company_data()
    for proj in data["projects"]:
        if proj["id"] == proj_id:
            for field, value in update.dict(exclude_unset=True).items():
                proj[field] = value
            save_company_data(data)
            return proj
    raise HTTPException(status_code=404, detail="Project not found")



@router.get("/Locations", status_code=status.HTTP_200_OK, dependencies=[Depends(get_current_user)])
def get_locations():
    data = load_company_data()
    return data.get("locations")



@router.get("/Locations/{loc_id}", dependencies=[Depends(get_current_user)])
def get_location_by_id(loc_id: str):
    data = load_company_data()
    for loc in data.get("locations", []):
        if loc["id"] == loc_id:
            return loc
    return {"detail": "Location not found"}, status.HTTP_404_NOT_FOUND


@router.post("/Locations", status_code=status.HTTP_201_CREATED, dependencies=[Depends(get_current_user)])
def create_location(location: LocationCreate):
    data = load_company_data()
    new_id = f"LOC{str(uuid.uuid4())[:8].upper()}"
    new_loc = location.dict()
    new_loc["id"] = new_id
    data["locations"].append(new_loc)
    save_company_data(data)
    return new_loc


@router.put("/Locations/{loc_id}", dependencies=[Depends(get_current_user)])
def update_location(loc_id: str, update: LocationUpdate):
    data = load_company_data()
    for loc in data["locations"]:
        if loc["id"] == loc_id:
            for field, value in update.dict(exclude_unset=True).items():
                loc[field] = value
            save_company_data(data)
            return loc
    raise HTTPException(status_code=404, detail="Location not found")
