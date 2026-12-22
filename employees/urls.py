from django.urls import path
from . import views
from .views import EmployeeViewSet, DepartmentViewSet, ProjectViewSet
from rest_framework.routers import DefaultRouter

# Create a router and register our ViewSets with it.
router = DefaultRouter()

router.register(r"projects", ProjectViewSet, basename="project")

router.register(r"departments", DepartmentViewSet, basename="department")

router.register(r"", EmployeeViewSet, basename="employee")

# The API URLs are now determined automatically by the router.
urlpatterns = router.urls


# employee_list = EmployeeViewSet.as_view({
#     "get": "list",
#     "post": "create"
# })

# employee_detail = EmployeeViewSet.as_view({
#     "get": "retrieve",
#     "put": "update",
#     "patch": "partial_update",
#     "delete": "destroy"
# })

# urlpatterns = [
#     path("", employee_list, name="employee_list"),
#     path("<int:pk>/", employee_detail, name="employee_detail")
# ]

# urlpatterns =[
#     path("hello/", views.hello, name="hello"),
#     path("count/", views.employee_count, name="employee_count"),
#     path("", views.EmployeeListAPIView.as_view(), name="employee_list"),
#     path("<int:employee_id>/", views.EmployeeDetailAPIView.as_view(), name="employee_detail"),
# ]
