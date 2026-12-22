from rest_framework import serializers
from .models import Employee, Department, EmployeeProfile, Project
from django.db import transaction


class EmployeeProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeProfile
        fields = [
            "id",
            "phone_number",
            "address",
            "date_of_birth",
        ]


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = [
            "id",
            "name",
            "description",
        ]


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
        ]


class EmployeeSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    department = DepartmentSerializer(read_only=True)
    profile = EmployeeProfileSerializer(required=False)
    projects = ProjectSerializer(many=True, read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source="department",
        write_only=True,
        required=False,
        allow_null=True,
    )
    project_ids = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(),
        source="projects",
        many=True,
        write_only=True,
        required=False,
    )

    class Meta:
        model = Employee
        fields = [
            "id",
            "first_name",
            "last_name",
            "full_name",
            "email",
            "date_joined",
            "is_active",
            "department",
            "department_id",
            "profile",
            "projects",
            "project_ids",
        ]

        read_only_fields = [
            "id",
            "date_joined",
        ]

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"

    def validate_first_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "First name must contain at least 2 characters."
            )
        return value.strip()

    # def validate_email(self, value):
    #     email = value.lower()

    #     if not email.endswith("@company.com"):
    #         raise serializers.ValidationError(
    #             "Only company email addresses are allowed."
    #         )

    #     return email

    def validate(self, attrs):
        first_name = attrs.get("first_name", getattr(self.instance, "first_name", ""))

        last_name = attrs.get("last_name", getattr(self.instance, "last_name", ""))

        if first_name.lower() == last_name.lower():
            raise serializers.ValidationError(
                "First name and last name cannot be identical."
            )

        return attrs

    @transaction.atomic
    def create(self, validated_data):
        profile_data = validated_data.pop("profile", None)

        employee = super().create(validated_data)

        if profile_data is not None:
            EmployeeProfile.objects.create(employee=employee, **profile_data)

        return employee

    @transaction.atomic
    def update(self, instance, validated_data):
        profile_data = validated_data.pop("profile", None)

        employee = super().update(instance, validated_data)

        if profile_data is not None:
            EmployeeProfile.objects.update_or_create(
                employee=employee, defaults=profile_data
            )

        return employee


class EmployeeListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            "id",
            "first_name",
            "last_name",
            "is_active",
        ]


class DepartmentDetailSerializer(serializers.ModelSerializer):
    employees = EmployeeListSerializer(many=True, read_only=True)

    class Meta:
        model = Department
        fields = [
            "id",
            "name",
            "description",
            "employees",
        ]


class ProjectDetailSerializer(serializers.ModelSerializer):
    employees = EmployeeListSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "employees"
        ]
