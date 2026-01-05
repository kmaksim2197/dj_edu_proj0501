from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Course(models.Model):
    class CourseType(models.TextChoices):
        PROGRAMMING = 'PROGRAM', 'Programming'
        ENGLISH = 'EN', 'ENGLISH'
        DESIGN = 'DESIGN', 'Design'

    class Active(models.TextChoices):
        ACTIVE = 'AC', 'Active'
        INACTIVE = 'INAC', 'Inactive'

    title = models.CharField(max_length=100)
    duration_month = models.PositiveSmallIntegerField(
        default=1,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(24)
        ]
    )
    course_type = models.CharField(
        max_length=50,
        choices=CourseType.choices
        )
    active = models.CharField(
        max_length=20,
        choices=Active.choices,
        default=Active.INACTIVE
        )


class Mentor(models.Model):
    class Level(models.TextChoices):
        JUNIOR = 'JR', 'Junior'
        MIDDLE = 'MD', 'Middle'
        SENIOR = 'SN', 'Senior'

    class Active(models.TextChoices):
        ACTIVE = 'AC', 'Active'
        INACTIVE = 'INAC', 'Inactive'

    lastname = models.CharField(max_length=100)
    firstname = models.CharField(max_length=100)
    level = models.CharField(
        max_length=50,
        choices=Active.choices
    )
    active = models.CharField(
        max_length=20,
        choices=Active.choices,
        default=Active.INACTIVE
    )
    courses = models.ManyToManyField(Course, related_name='mentors')


class Student(models.Model):
    class Status(models.Model):
        ACTIVE = 'AC', 'Active'
        INACTIVE = 'INAC', 'Inactive'
        FINISHED = 'FN', 'Finished'

    lastname = models.CharField(max_length=100)
    firstname = models.CharField(max_length=100)
    tel_number = models.CharField(max_length=50)
    date = models.DateTimeField()


class Group(models.Model):
    group_name = models.CharField(max_length=100)