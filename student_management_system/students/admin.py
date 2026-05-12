from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    # Display fields in admin table
    list_display = ('id', 'name', 'email', 'course', 'age')

    # Search functionality
    search_fields = ('name', 'email', 'course')