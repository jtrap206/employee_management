from django.urls import path
from . import views

urlpatterns =[
    path("hello/", views.hello, name="hello"),
    path("count/", views.employee_count, name="employee_count"),
    path("", views.EmployeeListAPIView.as_view(), name="employee_list"),
    path("<int:employee_id>/", views.EmployeeDetailAPIView.as_view(), name="employee_detail"),
]