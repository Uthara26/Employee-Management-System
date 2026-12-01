from fastapi import APIRouter, Depends, status

from app.models.employee import Employee, EmployeeCreate, EmployeeUpdate
from app.repositories.employee_repository import EmployeeRepository
from app.services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])
_repository = EmployeeRepository()


def get_employee_service() -> EmployeeService:
    return EmployeeService(_repository)


@router.get("", response_model=list[Employee])
def get_all_employees(service: EmployeeService = Depends(get_employee_service)):
    return service.get_all_employees()


@router.get("/{employee_id}", response_model=Employee)
def get_employee_by_id(employee_id: int, service: EmployeeService = Depends(get_employee_service)):
    return service.get_employee_by_id(employee_id)


@router.post("", response_model=Employee, status_code=status.HTTP_201_CREATED)
def add_employee(data: EmployeeCreate, service: EmployeeService = Depends(get_employee_service)):
    return service.add_employee(data)


@router.put("/{employee_id}", response_model=Employee)
def update_employee(employee_id: int, data: EmployeeUpdate, service: EmployeeService = Depends(get_employee_service)):
    return service.update_employee(employee_id, data)


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee_by_id(employee_id: int, service: EmployeeService = Depends(get_employee_service)):
    service.delete_employee_by_id(employee_id)


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
def delete_all_employees(service: EmployeeService = Depends(get_employee_service)):
    service.delete_all_employees()
