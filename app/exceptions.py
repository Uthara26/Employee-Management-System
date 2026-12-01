class EmployeeException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class EmployeeNotFoundException(EmployeeException):
    def __init__(self, employee_id: int):
        super().__init__(f"Employee with ID {employee_id} not found", 404)


class DuplicateEmployeeException(EmployeeException):
    def __init__(self, employee_id: int):
        super().__init__(f"Employee with ID {employee_id} already exists", 409)
