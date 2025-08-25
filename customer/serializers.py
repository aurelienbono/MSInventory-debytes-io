from rest_framework import serializers 
from .models import *
import re

class CustomersSerializer(serializers.ModelSerializer):
    class Meta : 
        model = Customers 
        fields = ['id', 'email', 'password', 'full_name']
        write_only_fields = [ 'date_joined', 'updated_at' , 'id']
        
    def create(self, validated_data) : 
        
        user = Customers.objects.create(**validated_data)
        user.set_password(validated_data['password'])
        user.save()
        
        return user

    
    def validate_password(self, value):
        
        if len(value) < 8 : 
            raise serializers.ValidationError("Password must be at least 8 characters long.")
        
        return value
    

