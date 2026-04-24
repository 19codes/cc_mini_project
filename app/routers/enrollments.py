from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .. import crud, schemas, database, auth
from ..models import User

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/", response_model=schemas.EnrollmentResponse)
async def create_enrollment(
    enrollment: schemas.EnrollmentCreate, 
    db: AsyncSession = Depends(database.get_db),
    current_user: User = Depends(auth.get_current_user)
):
    return await crud.create_enrollment(db=db, enrollment=enrollment)
