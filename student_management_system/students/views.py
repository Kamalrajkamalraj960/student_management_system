from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# Home page - show all students

def home(request):
    # Fetch all students from database
    students = Student.objects.all().order_by('-id')

    return render(request, 'students/home.html', {
        'students': students
    })


# Add new student

def add_student(request):
    # Check request method
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)

        # Validate form
        if form.is_valid():
            form.save()

            # Redirect to home page
            return redirect('home')

    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {
        'form': form
    })


# Update existing student

def update_student(request, student_id):
    # Get student object
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = StudentForm(instance=student)

    return render(request, 'students/update_student.html', {
        'form': form
    })


# Delete student

def delete_student(request, student_id):
    # Get student object
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()

        return redirect('home')

    return render(request, 'students/delete_student.html', {
        'student': student
    })