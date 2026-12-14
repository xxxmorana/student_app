from fastapi import APIRouter, HTTPException, status

from schemas.student_schema import StudentCreate, StudentUpdate
from service.student_service import StudentService

student_router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

service = StudentService()


@student_router.get("/")
def get_students():
    return service.get_students()


@student_router.get("/{student_id}")
def get_student(student_id: int):
    try:
        return service.get_student(student_id)
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@student_router.post("/", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    try:
        student_id = service.register_student(student.model_dump())
        return {
            "message": "Student registered successfully",
            "id": student_id
        }
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@student_router.put("/{student_id}")
def update_student(student_id: int, student: StudentUpdate):
    try:
        return service.update_student(student_id, student.model_dump())
    except ValueError as e:
        raise HTTPException(status_code=404 if str(e) == "Student not found" else 400, detail=str(e))


@student_router.delete("/{student_id}")
def delete_student(student_id: int):
    try:
        service.delete_student(student_id)
        return {"message": "Student deleted successfully"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
