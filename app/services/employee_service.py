from app.exceptions import DuplicateEmployeeException, EmployeeNotFoundException
from app.models.employee import Employee, EmployeeCreate, EmployeeUpdate
from app.repositories.employee_repository import EmployeeRepository


class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_all_employees(self) -> list[Employee]:
        return self.repository.get_all()

    def get_employee_by_id(self, employee_id: int) -> Employee:
        employee = self.repository.get_by_id(employee_id)
        if employee is None:
            raise EmployeeNotFoundException(employee_id)
        return employee

    def add_employee(self, data: EmployeeCreate) -> Employee:
        if self.repository.get_by_id(data.id) is not None:
            raise DuplicateEmployeeException(data.id)
        employee = Employee(id=data.id, **data.model_dump(exclude={"id"}))
        return self.repository.add(employee)

    def update_employee(self, employee_id: int, data: EmployeeUpdate) -> Employee:
        if self.repository.get_by_id(employee_id) is None:
            raise EmployeeNotFoundException(employee_id)
        employee = Employee(id=employee_id, **data.model_dump())
        return self.repository.update(employee_id, employee)

    def delete_employee_by_id(self, employee_id: int) -> None:
        if not self.repository.delete_by_id(employee_id):
            raise EmployeeNotFoundException(employee_id)

    def delete_all_employees(self) -> None:
        self.repository.delete_all()
