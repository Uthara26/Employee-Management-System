from fastapi.testclient import TestClient

from app.api.routes import _repository
from app.main import app

client = TestClient(app)


def setup_function():
    _repository.delete_all()


def employee_payload(employee_id=1):
    return {
        "id": employee_id,
        "name": "Alex Morgan",
        "age": 30,
        "salary": 50000,
        "designation": "Developer",
    }


def test_add_and_get_employee():
    response = client.post("/employees", json=employee_payload())
    assert response.status_code == 201
    assert response.json()["id"] == 1

    response = client.get("/employees/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Alex Morgan"


def test_duplicate_employee():
    client.post("/employees", json=employee_payload())
    response = client.post("/employees", json=employee_payload())
    assert response.status_code == 409


def test_validation():
    payload = employee_payload()
    payload["age"] = 12
    response = client.post("/employees", json=payload)
    assert response.status_code == 422


def test_update_and_delete_employee():
    client.post("/employees", json=employee_payload())
    update = {"name": "Sam Taylor", "age": 32, "salary": 60000, "designation": "Senior Developer"}
    response = client.put("/employees/1", json=update)
    assert response.status_code == 200
    assert response.json()["name"] == "Sam Taylor"

    response = client.delete("/employees/1")
    assert response.status_code == 204


def test_delete_all_and_get_all():
    client.post("/employees", json=employee_payload(1))
    client.post("/employees", json=employee_payload(2))
    response = client.delete("/employees")
    assert response.status_code == 204
    assert client.get("/employees").json() == []
