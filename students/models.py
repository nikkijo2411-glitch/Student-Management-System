
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    age = models.PositiveIntegerField()

    def __str__(self):
        return self.name
from django.utils import timezone

class Attendance(models.Model):

    STATUS_CHOICES = [
        ("Present", "Present"),
        ("Absent", "Absent"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField(default=timezone.localdate)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    
class Meta:
    constraints = [
        models.UniqueConstraint(
            fields=["student", "date"],
            name="unique_student_attendance_per_day"
        )
    ]


    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"


# Create your models here.
