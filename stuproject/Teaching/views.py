from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_protect, csrf_exempt
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Teacher, NonTeaching
from .forms import TeacherForm, NonTeachingForm
from .serializers import TeacherSerializer, NonTeachingSerializer


# Teacher Views (Web Interface)

@csrf_protect
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'Teachingapp/teacher_list.html', {'teachers': teachers})


@csrf_protect
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('teacher_list')
    return render(request, 'Teachingapp/teacher_form.html', {'form': form, 'title': 'Add Teacher'})


@csrf_protect
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=teacher)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('teacher_list')
    return render(request, 'Teachingapp/teacher_form.html', {'form': form, 'title': 'Edit Teacher'})


@csrf_protect
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')
    # Optional confirmation page
    return render(request, 'Teachingapp/teacher_confirm_delete.html', {'teacher': teacher})


# Non-Teaching Staff Views (Web Interface)

@csrf_protect
def staff_list(request):
    staff = NonTeaching.objects.all()
    return render(request, 'Teachingapp/staff_list.html', {'staff': staff})


@csrf_protect
def staff_create(request):
    form = NonTeachingForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('staff_list')
    return render(request, 'Teachingapp/staff_form.html', {'form': form, 'title': 'Add Non-Teaching Staff'})


@csrf_protect
def staff_update(request, pk):
    staff = get_object_or_404(NonTeaching, pk=pk)
    form = NonTeachingForm(request.POST or None, instance=staff)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('staff_list')
    return render(request, 'Teachingapp/staff_form.html', {'form': form, 'title': 'Edit Non-Teaching Staff'})


@csrf_protect
def staff_delete(request, pk):
    staff = get_object_or_404(NonTeaching, pk=pk)
    if request.method == 'POST':
        staff.delete()
        return redirect('staff_list')
    # Optional confirmation page
    return render(request, 'Teachingapp/staff_confirm_delete.html', {'staff': staff})

# Teacher API (CSRF Exempt)

@api_view(['GET', 'POST'])
@csrf_exempt
def teacher_list_api(request):
    if request.method == 'GET':
        teachers = Teacher.objects.all().order_by('id')
        serializer = TeacherSerializer(teachers, many=True)
        data = serializer.data
        # Reassign sequential IDs
        for index, teacher in enumerate(data, start=1):
            teacher['id'] = index
        return Response(data)

    elif request.method == 'POST':
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@csrf_exempt
def teacher_detail_api(request, pk):
    try:
        teacher = Teacher.objects.get(pk=pk)
    except Teacher.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TeacherSerializer(teacher)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TeacherSerializer(teacher, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        teacher.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# Non-Teaching Staff API (CSRF Exempt)
@api_view(['GET', 'POST'])
@csrf_exempt
def staff_list_api(request):
    if request.method == 'GET':
        staff = NonTeaching.objects.all().order_by('id')
        serializer = NonTeachingSerializer(staff, many=True)
        data = serializer.data
        for index, s in enumerate(data, start=1):
            s['id'] = index
        return Response(data)

    elif request.method == 'POST':
        serializer = NonTeachingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@csrf_exempt
def staff_detail_api(request, pk):
    try:
        staff = NonTeaching.objects.get(pk=pk)
    except NonTeaching.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = NonTeachingSerializer(staff)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = NonTeachingSerializer(staff, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        staff.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
