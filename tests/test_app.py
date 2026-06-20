import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config.update({"TESTING": True})
    with flask_app.test_client() as client:
        yield client


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"


def test_get_todos(client):
    res = client.get("/todos")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)


def test_create_todo(client):
    res = client.post("/todos", json={"task": "Write tests"})
    assert res.status_code == 201
    body = res.get_json()
    assert body["task"] == "Write tests"
    assert body["done"] is False


def test_create_todo_missing_task(client):
    res = client.post("/todos", json={})
    assert res.status_code == 400


def test_update_todo(client):
    create_res = client.post("/todos", json={"task": "Temp task"})
    todo_id = create_res.get_json()["id"]

    update_res = client.put(f"/todos/{todo_id}", json={"done": True})
    assert update_res.status_code == 200
    assert update_res.get_json()["done"] is True


def test_delete_todo(client):
    create_res = client.post("/todos", json={"task": "To be deleted"})
    todo_id = create_res.get_json()["id"]

    delete_res = client.delete(f"/todos/{todo_id}")
    assert delete_res.status_code == 200

    delete_again = client.delete(f"/todos/{todo_id}")
    assert delete_again.status_code == 404
