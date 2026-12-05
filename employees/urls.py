from django.urls import path
from . import views

urlpatterns =[
    path("hello/", views.hello, name="hello"),
    path("count/", views.employee_count, name="employee_count"),
    path("", views.employee_list, name="employee_list"),
    path("<int:employee_id>/", views.employee_detail, name="employee_detail"),
]