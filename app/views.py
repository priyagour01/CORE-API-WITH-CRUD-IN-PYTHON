from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Student

# Create your views here.

@csrf_exempt
def student_list_create(request):
    if request.method == 'GET':
        students = list(Student.objects.values())
        return JsonResponse(students, safe=False)

    elif request.method == 'POST':
        data = json.loads(request.body)
        student = Student.objects.create(
            name=data['name'],
            email=data['email'],
            age=data['age'],
            course=data['course']
        )
        return JsonResponse({'id': student.id, 'message': 'Student created successfully!'})


@csrf_exempt
def student_detail(request, id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return JsonResponse({'error': 'Student not found'}, status=404)

    if request.method == 'GET':
        return JsonResponse({
            'id': student.id,
            'name': student.name,
            'email': student.email,
            'age': student.age,
            'course': student.course
        })

    elif request.method in ['PUT', 'PATCH']:
        data = json.loads(request.body)
        student.name = data.get('name', student.name)
        student.email = data.get('email', student.email)
        student.age = data.get('age', student.age)
        student.course = data.get('course', student.course)
        student.save()
        return JsonResponse({'message': 'Student updated successfully!'})

    elif request.method == 'DELETE':
        student.delete()
        return JsonResponse({'message': 'Student deleted successfully!'})

