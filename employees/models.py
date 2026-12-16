from django.db import models

class Department(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_joined = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="employees"
    )
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.email}"

class EmployeeProfile(models.Model):
    employee = models.OneToOneField(
        Employee,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    
    phone_number = models.CharField(
        max_length=20,
        blank=True
    )
    
    address = models.TextField(blank=True)
    
    date_of_birth = models.DateField(
        null=True,
        blank=True
    )
    
    def __str__(self):
        return f"{self.employee} Profile"

class Project(models.Model):
    name = models.CharField(max_length=100)
    
    description = models.TextField(blank=True)
    
    employees = models.ManyToManyField(
        Employee,
        related_name="projects",
        blank=True
    )
    
    def __str__(self):
        return self.name