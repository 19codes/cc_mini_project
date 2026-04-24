from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException, status
import sqlalchemy.exc
from . import models, schemas

# Users
async def get_user_by_username(db: AsyncSession, username: str):
    result = await db.execute(select(models.User).filter(models.User.username == username))
    return result.scalars().first()

async def create_user(db: AsyncSession, user: schemas.UserCreate, hashed_password: str):
    db_user = models.User(username=user.username, hashed_password=hashed_password)
    db.add(db_user)
    try:
        await db.commit()
        await db.refresh(db_user)
    except sqlalchemy.exc.IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already registered")
    return db_user

# Students
async def create_student(db: AsyncSession, student: schemas.StudentCreate):
    db_student = models.Student(name=student.name, age=student.age, email=student.email)
    db.add(db_student)
    try:
        await db.commit()
        await db.refresh(db_student)
    except sqlalchemy.exc.IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    return db_student

async def get_student(db: AsyncSession, student_id: int):
    result = await db.execute(select(models.Student).filter(models.Student.id == student_id))
    db_student = result.scalars().first()
    if not db_student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return db_student

# Courses
async def create_course(db: AsyncSession, course: schemas.CourseCreate):
    db_course = models.Course(title=course.title, description=course.description)
    db.add(db_course)
    await db.commit()
    await db.refresh(db_course)
    return db_course

async def get_course(db: AsyncSession, course_id: int):
    result = await db.execute(select(models.Course).filter(models.Course.id == course_id))
    db_course = result.scalars().first()
    if not db_course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    return db_course

# Enrollments
async def create_enrollment(db: AsyncSession, enrollment: schemas.EnrollmentCreate):
    # Verify student exists
    await get_student(db, enrollment.student_id)
    # Verify course exists
    await get_course(db, enrollment.course_id)
    
    # Check if already enrolled
    result = await db.execute(
        select(models.Enrollment).filter(
            models.Enrollment.student_id == enrollment.student_id, 
            models.Enrollment.course_id == enrollment.course_id
        )
    )
    if result.scalars().first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Student already enrolled in this course")

    db_enrollment = models.Enrollment(student_id=enrollment.student_id, course_id=enrollment.course_id)
    db.add(db_enrollment)
    await db.commit()
    return {"message": "Enrollment successful"}

async def get_student_courses(db: AsyncSession, student_id: int):
    # Verify student exists
    await get_student(db, student_id)
    
    result = await db.execute(
        select(models.Enrollment.course_id).filter(models.Enrollment.student_id == student_id)
    )
    course_ids = [row for row in result.scalars()]
    return {"enrolled_courses": course_ids}
