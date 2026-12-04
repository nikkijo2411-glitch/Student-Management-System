


from django.urls import path
from . import views

urlpatterns = [
    path("", views.add_student, name="add_student"),
    path("students/", views.student_list, name="student_list"),
    path("edit/<int:student_id>/", views.edit_student, name="edit_student"),
    path("delete/<int:student_id>/", views.delete_student, name="delete_student"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("attendance/", views.attendance, name="attendance"),
]




