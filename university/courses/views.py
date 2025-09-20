from django.shortcuts import render, get_object_or_404
from .models import Student, Instructor, Course

def home(request):
    return render(request, 'courses/home.html')

def student_list(request):
    students = Student.objects.all()
    return render(request, 'courses/student_list.html', {'students': students})

def instructor_list(request):
    instructors = Instructor.objects.all()
    return render(request, 'courses/instructor_list.html', {'instructors': instructors})

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'courses/course_detail.html', {'course': course})
