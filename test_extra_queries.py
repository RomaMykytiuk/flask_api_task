
from models import Group, Student, Course
from queries import (
    get_groups_with_student_count_at_most,
    get_students_by_course,
    add_new_student,
    delete_student_by_id,
    add_student_to_course,
    remove_student_from_course
)


def test_groups_with_student_count_at_most(app):
    with app.app_context():
        groups = get_groups_with_student_count_at_most(2)

        assert len(groups) == 2


def test_students_by_course(app):
    with app.app_context():
        students = get_students_by_course("Mathematics")

        assert len(students) == 2
        assert all(
            any(course.name == "Mathematics" for course in student.courses)
            for student in students
        )


def test_add_new_student(app):
    with app.app_context():
        group = Group.query.first()

        student = add_new_student("Test", "Student", group.id)

        assert student is not None
        assert student.first_name == "Test"


def test_delete_student_by_id(app):
    with app.app_context():
        student = Student.query.first()
        student_id = student.id

        result = delete_student_by_id(student_id)

        assert result is True
        assert db_student_missing(student_id)

def db_student_missing(student_id):
    from models import db
    return db.session.get(Student, student_id) is None

def test_add_student_to_course(app):
    with app.app_context():
        student = Student.query.first()
        course = Course.query.filter_by(name="Programming").first()

        result = add_student_to_course(student.id, course.id)

        assert result is True
        assert course in student.courses


def test_remove_student_from_course(app):
    with app.app_context():
        student = Student.query.first()
        course = Course.query.filter_by(name="Mathematics").first()

        result = remove_student_from_course(student.id, course.id)

        assert result is True
        assert course not in student.courses
