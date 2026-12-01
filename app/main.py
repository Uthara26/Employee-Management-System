from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.exceptions import EmployeeException

app = FastAPI(
    title="Employee Management API",
    description="Layered FastAPI application for employee CRUD operations",
    version="1.0.0",
)
app.include_router(router)


@app.exception_handler(EmployeeException)
async def employee_exception_handler(request: Request, exception: EmployeeException):
    return JSONResponse(status_code=exception.status_code, content={"detail": exception.message})


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exception: RequestValidationError):
    errors = []
    for error in exception.errors():
        field = ".".join(str(item) for item in error["loc"] if item != "body")
        errors.append({"field": field, "message": error["msg"]})
    return JSONResponse(status_code=422, content={"detail": "Validation failed", "errors": errors})


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "employee-management"}
