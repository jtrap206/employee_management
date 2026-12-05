from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import EmployeeSerializer


def hello(request):
    return HttpResponse("Hello from the Employees API!")

def employee_count(request):
    count = Employee.objects.count()
    return HttpResponse(f"Total employees: {count}")

@api_view(["GET", "POST"])
def employee_list(request):
    if request.method == "GET":
        employees = Employee.objects.all()
        
        serializer = EmployeeSerializer(
            employees,
            many=True
        )
        
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
    
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )        
   

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, employee_id):
    try:
        employee = Employee.objects.get(id=employee_id)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)
    
    elif request.method == "PUT":
        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
    elif request.method == "PATCH":
        serializer = EmployeeSerializer(
            employee,
            data=request.data,
            partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    
    elif request.method == "DELETE":
        employee.delete()
        
        return Response(status=status.HTTP_204_NO_CONTENT)