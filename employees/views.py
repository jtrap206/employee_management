from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import EmployeeSerializer
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework import generics, mixins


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

# class EmployeeListAPIView(APIView):
#     def get(self, request):
#         employees = Employee.objects.all()
        
#         serializer = EmployeeSerializer(
#             employees,
#             many=True
#         )
        
#         return Response(serializer.data)
    
#     def post(self, request):
#         serializer = EmployeeSerializer(data=request.data)
        
#         serializer.is_valid(raise_exception=True)
        
#         serializer.save()
        
#         return Response(
#             serializer.data,
#             status=status.HTTP_201_CREATED
#         )

class EmployeeListAPIView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView
):
    queryset = Employee.objects.all()
    serializer_class= EmployeeSerializer
    
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
            return self.create(request, *args, **kwargs)
        
# class EmployeeDetailAPIView(APIView):
#     def get(self, request, employee_id):
#         employee = get_object_or_404(Employee, id=employee_id)
        
#         serializer = EmployeeSerializer(employee)
        
#         return Response(serializer.data)
    
#     def put(self, request, employee_id):
#         employee = get_object_or_404(Employee, id=employee_id)
        
#         serializer = EmployeeSerializer(
#             employee,
#             data=request.data
#         )
        
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
        
#         return Response(serializer.data)
    
#     def patch(self, request, employee_id):
#         employee = get_object_or_404(Employee, id=employee_id)
        
#         serializer = EmployeeSerializer(
#             employee,
#             data=request.data,
#             partial=True
#         )
        
#         serializer.is_valid()
#         serializer.save
        
#         return Response(serializer.data)
    
#     def delete(self, request, employee_id):
#         employee = get_object_or_404(Employee, id=employee_id)
#         employee.delete
        
#         return Response(status=status.HTTP_204_NO_CONTENT)

class EmployeeDetailAPIView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    
    lookup_field = "pk"
    lookup_url_kwarg = "employee_id"
    
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
    
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    
    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)
    
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)