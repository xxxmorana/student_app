from sqlalchemy import delete, insert, select, update

from config.db import engine, students


class StudentRepository:

    # Retrieve all students

    def get_all(self):
        with engine.connect() as conn:
            stmt = select(students)
            result = conn.execute(stmt)
            return result.mappings().all()

    # Retrieve student by ID

    def get_by_id(self, student_id):
        with engine.connect() as conn:
            stmt = select(students).where(
                students.c.id == student_id
            )
            return conn.execute(stmt).mappings().first()

    def get_by_email(self, email):
        with engine.connect() as conn:
            stmt = select(students).where(students.c.email == email)
            return conn.execute(stmt).mappings().first()

    # Insert a student

    def create(self, student_data):
        with engine.begin() as conn:
            stmt = insert(students).values(**student_data)
            result = conn.execute(stmt)
            return result.inserted_primary_key[0]

    def update(self, student_id, student_data):
        with engine.begin() as conn:
            stmt = update(students).where(students.c.id == student_id).values(**student_data)
            result = conn.execute(stmt)
            return result.rowcount

    # Delete a student

    def delete(self, student_id):
        with engine.begin() as conn:
            stmt = delete(students).where(
                students.c.id == student_id
            )
            result = conn.execute(stmt)
            return result.rowcount
