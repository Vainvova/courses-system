from typing import Annotated

from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    name: Annotated[
        str,
        Field(
            title="Ім'я студента",
            description="Ім'я студента має бути довше ніж 2 символи",
            min_length=2,
        ),
    ]
    age: Annotated[
        int, Field(title="Вік студента", description="Вік студента має бути більше за 12", gt=12)
    ]
    major: Annotated[
        str,
        Field(
            title="Рівень освіти",
            description="Рівень освіти має бути довше ніж 2 символи",
            min_length=2,
        ),
    ]


class StudentCreate(StudentBase):
    pass


class Student(StudentBase):
    id: int

    class Config:
        from_attributes = True


class CourseBase(BaseModel):
    name: Annotated[
        str,
        Field(
            title="Назва курсу",
            description="Назва курсу має бути довше ніж 2 символи",
            min_length=2,
        ),
    ]
    instructor: Annotated[
        str,
        Field(
            title="Ім'я викладача",
            description="Ім'я викладача має бути довше ніж 2 символи",
            min_length=2,
        ),
    ]


class CourseCreate(CourseBase):
    pass


class Course(CourseBase):
    id: int
    students: list[Student] = []

    class Config:
        from_attributes = True
