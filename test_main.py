
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "success"


def test_stats(client):
    response = client.get("/stats")

    assert response.status_code == 200
    assert response.json == {
        "groups": 2,
        "students": 3,
        "courses": 2
    }


def test_get_all_students(client):
    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json) == 3


def test_get_student_by_id(client):
    response = client.get("/students/1")

    assert response.status_code == 200
    assert response.json["first_name"] == "Ivan"


def test_student_not_found(client):
    response = client.get("/students/999999")

    assert response.status_code == 404


def test_create_student(client):
    response = client.post("/students", json={
        "first_name": "Test",
        "last_name": "Student",
        "group_id": 1
    })

    assert response.status_code == 201
    assert response.json["first_name"] == "Test"


def test_create_student_without_data(client):
    response = client.post("/students", json={})

    assert response.status_code == 400


def test_delete_student(client):
    response = client.delete("/students/1")

    assert response.status_code == 200


def test_delete_nonexistent_student(client):
    response = client.delete("/students/999999")

    assert response.status_code == 404
