# Employee Management FastAPI

A separate layered FastAPI application for employee CRUD operations.

## Run

```bash
cd employee-fastapi
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open the API at http://127.0.0.1:8000 and Swagger at http://127.0.0.1:8000/docs.

## Structure

- `app/api/routes.py`: HTTP routes
- `app/models/employee.py`: Pydantic request and response models
- `app/services/employee_service.py`: business rules
- `app/repositories/employee_repository.py`: in-memory persistence
- `app/exceptions.py`: domain exceptions
- `app/main.py`: application, handlers, and validation responses

## Employee fields

`id`, `name`, `age`, `salary`, and `designation`.

## Endpoints

- `GET /employees`: get all employees
- `GET /employees/{employee_id}`: get an employee by ID
- `POST /employees`: add an employee
- `PUT /employees/{employee_id}`: replace/update an employee
- `DELETE /employees/{employee_id}`: delete an employee by ID
- `DELETE /employees`: delete all employees

Data is stored in memory and resets when the server restarts.

## Tests

```bash
pytest
```
