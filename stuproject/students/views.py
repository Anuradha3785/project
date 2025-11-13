from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_protect, csrf_exempt
from .serializers import StudentSerializer
from .models import Student
from .forms import StudentForm
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Regular Django Web Views
# Home page 
def home(request):
    students = Student.objects.all()
    return render(request, 'studentsapp/home.html', {'students': students})


# List all students
def student_list(request):
    students = Student.objects.all()
    return render(request, 'studentsapp/list.html', {'students': students})


# Create a new student
@csrf_protect
def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'studentsapp/create.html', {'form': form, 'title': 'Add student'})


# Edit an existing student
@csrf_protect
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'studentsapp/create.html', {'form': form, 'title': 'Edit student'})


# Secure delete student view (POST only, CSRF protected)
@csrf_protect
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    
# REST API Views (CSRF exempt)

# Get all students OR create a new one
@api_view(['GET', 'POST'])
@csrf_exempt  # Safe for API endpoints (not browser forms)
def student_list_api(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Get, update, or delete a single student by ID
@api_view(['GET', 'PUT', 'DELETE'])
@csrf_exempt  # Safe for REST API
def student_detail_api(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
