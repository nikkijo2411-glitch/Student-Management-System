

from django.utils import timezone
from django.db import models
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Attendance



@login_required
def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        roll_number = request.POST.get("roll_number", "").strip()
        age = request.POST.get("age", "").strip()

        if not name or not roll_number or not age:
            return render(request, "students/add_student.html", {
                "error": "All fields are required!"
            })

        if not age.isdigit() or int(age) <= 0:
            return render(request, "students/add_student.html", {
                "error": "Please enter a valid age!"
            })

        if Student.objects.filter(roll_number=roll_number).exists():
            return render(request, "students/add_student.html", {
                "error": "Roll number already exists!"
            })

        Student.objects.create(
            name=name,
            roll_number=roll_number,
            age=int(age)
        )

        return redirect("student_list")

    return render(request, "students/add_student.html")


@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()

    students = Student.objects.all()

    if query:
        filters = (
            Q(name__icontains=query) |
            Q(roll_number__icontains=query)
        )

        if query.isdigit():
            filters |= Q(age=int(query))

        students = students.filter(filters)

    return render(request, "students/student_list.html", {
        "students": students,
        "query": query
    })




@login_required
def edit_student(request, student_id):
    student = Student.objects.get(id=student_id)

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        age = request.POST.get("age", "").strip()

        if not name or not age:
            return render(request, "students/edit_student.html", {
                "student": student,
                "error": "All fields are required!"
            })

        if not age.isdigit() or int(age) <= 0:
            return render(request, "students/edit_student.html", {
                "student": student,
                "error": "Please enter a valid age!"
            })

        student.name = name
        student.age = int(age)
        student.save()

        return redirect("student_list")

    return render(request, "students/edit_student.html", {
        "student": student
    })


@login_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        student.delete()
        return redirect("student_list")

    return render(request, "students/delete_student.html", {
        "student": student
    })






@login_required
def dashboard(request):
    total_students = Student.objects.count()

    recent_students = Student.objects.order_by("-id")[:5]

    average_age = Student.objects.aggregate(
        avg_age=models.Avg("age")
    )["avg_age"]

    youngest = Student.objects.order_by("age").first()
    oldest = Student.objects.order_by("-age").first()

    return render(request, "students/dashboard.html", {
        "total_students": total_students,
        "recent_students": recent_students,
        "average_age": average_age,
        "youngest": youngest,
        "oldest": oldest,
    })

@login_required
def attendance(request):
    students = Student.objects.all()

    if request.method == "POST":
        student_id = request.POST.get("student")
        status = request.POST.get("status")

        if not student_id or not status:
            return render(request, "students/attendance.html", {
                "students": students,
                "records": Attendance.objects.filter(
                    date=timezone.localdate()
                ),
                "error": "Please select a student and attendance status!"
            })

        if status not in ["Present", "Absent"]:
            return render(request, "students/attendance.html", {
                "students": students,
                "records": Attendance.objects.filter(
                    date=timezone.localdate()
                ),
                "error": "Invalid attendance status!"
            })

        student = get_object_or_404(Student, id=student_id)

        Attendance.objects.update_or_create(
            student=student,
            date=timezone.localdate(),
            defaults={"status": status}
        )

        return redirect("attendance")

    records = Attendance.objects.filter(
        date=timezone.localdate()
    )

    return render(request, "students/attendance.html", {
        "students": students,
        "records": records
    })
