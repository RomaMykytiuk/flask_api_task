
from models import Group, Student
from crud import (
    create_student,
    get_student,
    update_student,
    delete_student
)


def test_create_student(app):
    with app.app_context():
        group = Group.query.first()

        student = create_student("Test", "Student", group.id)

        assert student.id is not None
        assert student.first_name == "Test"
        assert student.last_name == "Student"


def test_get_student(app):
    with app.app_context():
        student = Student.query.first()

        result = get_student(student.id)

        assert result is not None
        assert result.id == student.id


def test_update_student(app):
    with app.app_context():
        student = Student.query.first()

        updated = update_student(
            student.id,
            first_name="Updated"
        )

        assert updated.first_name == "Updated"


def test_delete_student(app):
    with app.app_context():
        student = Student.query.first()
        student_id = student.id

        result = delete_student(student_id)

        assert result is True
        assert get_student(student_id) is None
