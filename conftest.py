
import pytest

from main import create_app
from config import Config
from models import db, Group, Student, Course


@pytest.fixture()
def app():
    test_database_uri = Config.SQLALCHEMY_DATABASE_URI.set(
        database="flask_school_test"
    )

    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": test_database_uri
    })

    with app.app_context():
        # Очищаємо тільки тестову базу
        db.drop_all()
        db.create_all()

        # Створюємо тестові групи
        group1 = Group(name="AA-01")
        group2 = Group(name="AA-02")

        # Створюємо тестові курси
        course1 = Course(name="Mathematics", description="Math course")
        course2 = Course(name="Programming", description="Python course")

        # Створюємо тестових студентів
        student1 = Student(
            first_name="Ivan",
            last_name="Petrenko",
            group=group1
        )
        student2 = Student(
            first_name="Oleh",
            last_name="Ivanenko",
            group=group1
        )
        student3 = Student(
            first_name="Anna",
            last_name="Shevchenko",
            group=group2
        )

        student1.courses.append(course1)
        student2.courses.append(course1)
        student3.courses.append(course2)

        db.session.add_all([
            group1, group2,
            course1, course2,
            student1, student2, student3
        ])
        db.session.commit()

        yield app

        # Прибираємо після тесту
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
