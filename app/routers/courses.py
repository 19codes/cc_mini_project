from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .. import crud, schemas, database, auth
from ..models import User

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=schemas.CourseResponse)
async def create_course(
    course: schemas.CourseCreate, 
    db: AsyncSession = Depends(database.get_db),
    current_user: User = Depends(auth.get_current_user)
):
    return await crud.create_course(db=db, course=course)

@router.get("/{course_id}", response_model=schemas.CourseResponse)
async def get_course(
    course_id: int, 
    db: AsyncSession = Depends(database.get_db),
    current_user: User = Depends(auth.get_current_user)
):
    return await crud.get_course(db=db, course_id=course_id)
