import re

from repository.student_repository import StudentRepository


class StudentService:

    def __init__(self):
        self.repository = StudentRepository()

    # Get all students
    def get_students(self):
        return self.repository.get_all()

    # Get student by ID
    def get_student(self, student_id):
        student = self.repository.get_by_id(student_id)

        if student is None:
            raise ValueError("Student not found")

        return student

    # Register student
    def register_student(self, student_data):
        self._validate(student_data)

        if self.repository.get_by_email(student_data["email"]):
            raise ValueError("Email already registered")

        return self.repository.create(student_data)

    def update_student(self, student_id, student_data):
        self.get_student(student_id)
        self._validate(student_data)
        existing = self.repository.get_by_email(student_data["email"])
        if existing and existing["id"] != student_id:
            raise ValueError("Email already registered")
        self.repository.update(student_id, student_data)
        return self.repository.get_by_id(student_id)

    def delete_student(self, student_id):
        self.get_student(student_id)
        self.repository.delete(student_id)
        return True

    @staticmethod
    def _validate(student_data):
        if not student_data.get("name") or not str(student_data["name"]).strip():
            raise ValueError("Name is required")

        if student_data.get("age") is None or student_data["age"] < 18:
            raise ValueError("Student age must be 18 or above")
        email = str(student_data.get("email", ""))
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
            raise ValueError("Invalid email format")
