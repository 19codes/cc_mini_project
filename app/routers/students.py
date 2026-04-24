from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .. import crud, schemas, database, auth
from ..models import User

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=schemas.StudentResponse)
async def create_student(
    student: schemas.StudentCreate, 
    db: AsyncSession = Depends(database.get_db),
    current_user: User = Depends(auth.get_current_user)
):
    return await crud.create_student(db=db, student=student)

@router.get("/{student_id}", response_model=schemas.StudentResponse)
async def get_student(
    student_id: int, 
    db: AsyncSession = Depends(database.get_db),
    current_user: User = Depends(auth.get_current_user)
):
    return await crud.get_student(db=db, student_id=student_id)

@router.get("/{student_id}/courses/", response_model=schemas.EnrolledCoursesResponse)
async def get_student_courses(
    student_id: int, 
    db: AsyncSession = Depends(database.get_db),
    current_user: User = Depends(auth.get_current_user)
):
    return await crud.get_student_courses(db=db, student_id=student_id)
