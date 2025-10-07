from rest_framework import serializers
from todo.models import Todo
from django.contrib.auth.models import User


class Todoserializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = ['task','is_completed']

    def create(self, validated_data):
        task = validated_data['task']
        # is_completed = validated_data['is_completed']
        user = self.context['request'].user

        todo =Todo.objects.create(
            task = task,
            # is_completed=is_completed,
            user = user
        )

        return todo 
    

# user registration and login serializer

class RegisterSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only = True,required=True,)
    class Meta:
        model = User
        fields = ['username','password','password2']
    
    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Both password doesnot match")
        
        return data
    
    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True,write_only=True)

    def validate(self, attrs):

        if not User.objects.filter(username= attrs['username']).exists():
            raise serializers.ValidationError('username is not registed')
        
        return attrs
    

        