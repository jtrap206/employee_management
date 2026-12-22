from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee, Department, Project
from django.http import JsonResponse
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework import viewsets, status
from .serializers import (
    EmployeeSerializer,
    DepartmentSerializer,
    DepartmentDetailSerializer,
    EmployeeListSerializer,
    ProjectDetailSerializer
)
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework import generics, mixins


def hello(request):
    return HttpResponse("Hello from the Employees API!")


def employee_count(request):
    count = Employee.objects.count()
    return HttpResponse(f"Total employees: {count}")


# Class-based views
@api_view(["GET", "POST"])
def employee_list(request):
    if request.method == "GET":
        employees = Employee.objects.all()

        serializer = EmployeeSerializer(employees, many=True)

        return Response(serializer.data)

    elif request.method == "POST":
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def employee_detail(request, employee_id):
    try:
        employee = Employee.objects.get(id=employee_id)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = EmployeeSerializer(employee, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "PATCH":
        serializer = EmployeeSerializer(employee, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        employee.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


# Generic views
class EmployeeListAPIView(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class EmployeeDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_url_kwarg = "employee_id"


# viewsets
# class EmployeeViewSet(viewsets.ViewSet):
#     def list(self, request):
#         employees = Employee.objects.all()
#         serializer = EmployeeSerializer(
#             employees,
#             many=True
#         )
#         return Response(serializer.data)

#     def retrieve(self, request, pk=None):
#         employee = get_object_or_404(Employee, pk=pk)
#         serializer = EmployeeSerializer(
#             employee
#         )
#         return Response(serializer.data)

#     def create(self, request):
#         serializer = EmployeeSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()

#         return Response(
#             serializer.data,
#             status=status.HTTP_201_CREATED
#         )


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.action == "list":
            return queryset

        return queryset.select_related("department", "profile").prefetch_related(
            "projects"
        )

    def get_serializer_class(self):
        if self.action == "list":
            return EmployeeListSerializer

        return super().get_serializer_class()

    @action(detail=False, methods=["get"])
    def active(self, request):
        employees = self.get_queryset().filter(is_active=True)

        serializer = self.get_serializer(employees, many=True)

        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def deactivate(self, request, pk=None):
        employee = self.get_object()

        employee.is_active = False
        employee.save(update_fields=["is_active"])

        serializer = self.get_serializer(employee)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def inactive(self, request):
        employees = self.get_queryset().filter(is_active=False)

        serializer = self.get_serializer(employees, many=True)

        return Response(serializer.data)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    def get_serializer_class(self):
        if self.action == "retrieve":
            return DepartmentDetailSerializer

        return super().get_serializer_class()

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.action == "retrieve":
            return queryset.prefetch_related("employees")

        return queryset

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectDetailSerializer
    
    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProjectDetailSerializer
        return super().get_serializer_class()

    def get_queryset(self):
        queryset = super().get_queryset()
        
        if self.action == "retrieve":
            return queryset.prefetch_related("employees")
        
        return queryset