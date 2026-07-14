from fastapi import APIRouter, HTTPException, status

from schemas import StudentCreate
from models import classrooms, students

router = APIRouter(
    prefix="",
    tags=["Students"]
)


@router.get("/classrooms")
def get_classrooms():
    return classrooms


@router.get("/students")
def get_students():
    return students


@router.post(
    "/students",
    status_code=status.HTTP_201_CREATED
)
def create_student(student_data: StudentCreate):

    classroom = next(
        (
            classroom
            for classroom in classrooms
            if classroom["id"] == student_data.class_id
        ),
        None
    )

    # Kiểm tra lớp tồn tại
    if classroom is None:
        raise HTTPException(
            status_code=404,
            detail="Lớp học không tồn tại"
        )

    # Kiểm tra trạng thái lớp
    if classroom["status"] == "CLOSED":
        raise HTTPException(
            status_code=400,
            detail="Lớp học đã đóng"
        )

    # Kiểm tra số lượng sinh viên
    current_students = [
        student
        for student in students
        if student["class_id"] == student_data.class_id
    ]

    if len(current_students) >= classroom["max_students"]:
        raise HTTPException(
            status_code=400,
            detail="Lớp học đã đủ số lượng"
        )

    # Kiểm tra trùng mã sinh viên
    duplicated_student = next(
        (
            student
            for student in students
            if student["student_code"] == student_data.student_code
        ),
        None
    )

    if duplicated_student:
        raise HTTPException(
            status_code=409,
            detail="Mã sinh viên đã tồn tại"
        )

    new_student = {
        "id": len(students) + 1,
        "student_code": student_data.student_code,
        "full_name": student_data.full_name,
        "class_id": student_data.class_id
    }

    students.append(new_student)

    return new_student