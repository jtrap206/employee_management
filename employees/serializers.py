from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "date_joined",
            "is_active",
        ]
        
        read_only_fields = [
        "id",
        "date_joined",
        ]
        
    def validate_first_name(self, value):
        if len(value.strip())<2:
            raise serializers.ValidationError(
                "First name must contain at least 2 characters."
            )
        return value.strip()
    
    def validate_email(self, value):
        email = value.lower()
        
        if not email.endswith("@company.com"):
            raise serializers.ValidationError(
                "Only company email addresses are allowed."
            )
        
        return email
    
    def validate(self, attrs):
        first_name = attrs.get(
            "first_name",
            getattr(self.instance, "first_name", "")
        )
        
        last_name = attrs.get(
                    "last_name",
                    getattr(self.instance, "last_name", "")
                )
        
        if first_name.lower() == last_name.lower():
            raise serializers.ValidationError(
                "First name and last name cannot be identical."
            )
            
        return attrs