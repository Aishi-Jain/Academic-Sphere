from django.db import models
from django.contrib.auth.models import AbstractUser


class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.code} - {self.name}"


class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('FACULTY', 'Faculty'),
        ('STUDENT', 'Student'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20, unique=True)
    year = models.IntegerField()
    semester = models.IntegerField()
    section = models.CharField(max_length=5)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.roll_number


class Faculty(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class Classroom(models.Model):
    room_no = models.CharField(max_length=20)
    capacity = models.IntegerField()
    department = models.ForeignKey(
    Department,
    on_delete=models.SET_NULL,
    null=True,
    blank=True
    )

    def __str__(self):
        return f"{self.room_no} ({self.department.code})"

class Circular(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    is_global = models.BooleanField(default=False)
    priority = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-priority', '-created_at']

    def __str__(self):
        return self.title

class Exam(models.Model):

    EXAM_TYPE = [
        ('MID1', 'Mid 1'),
        ('MID2', 'Mid 2'),
    ]

    exam_type = models.CharField(max_length=10, choices=EXAM_TYPE)
    year = models.IntegerField()   # 1,2,3,4
    semester = models.IntegerField()
    exam_date = models.DateField()

    def __str__(self):
        return f"{self.get_exam_type_display()} - Year {self.year}"
    
class ExamStudent(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.roll_number
    
class SeatingPlan(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20)
    bench_number = models.IntegerField()

    def __str__(self):
        return f"{self.roll_number} - {self.classroom.room_no}"
    
class RoomAllocation(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    start_roll = models.CharField(max_length=20)
    end_roll = models.CharField(max_length=20)
    student_count = models.IntegerField()

    def __str__(self):
        return f"{self.classroom.room_no} ({self.student_count})"