from app.models.employee import Employee


class EmployeeRepository:
    def __init__(self):
        self._employees: dict[int, Employee] = {}

    def get_all(self) -> list[Employee]:
        return list(self._employees.values())

    def get_by_id(self, employee_id: int) -> Employee | None:
        return self._employees.get(employee_id)

    def add(self, employee: Employee) -> Employee:
        self._employees[employee.id] = employee
        return employee

    def update(self, employee_id: int, employee: Employee) -> Employee:
        self._employees[employee_id] = employee
        return employee

    def delete_by_id(self, employee_id: int) -> bool:
        return self._employees.pop(employee_id, None) is not None

    def delete_all(self) -> None:
        self._employees.clear()
