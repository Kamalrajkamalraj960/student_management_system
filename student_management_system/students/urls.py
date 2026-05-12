from django.urls import path
from . import views


urlpatterns = [
    # Home page
    path('', views.home, name='home'),

    # Add student
    path('add/', views.add_student, name='add_student'),

    # Update student
    path('update/<int:student_id>/', views.update_student, name='update_student'),

    # Delete student
    path('delete/<int:student_id>/', views.delete_student, name='delete_student'),
]