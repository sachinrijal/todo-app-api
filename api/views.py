from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from todo.models import Todo
from todo.serializers import Todoserializer,RegisterSerializer,LoginSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

# Create your views here.

def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)

    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }

class TodoView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        task = Todo.objects.filter(user = request.user)

        if not task.exists():
            return Response({
                'message':'You dont have any task '
            },status=status.HTTP_200_OK)
        

        serializer = Todoserializer(task,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        data  = request.data
        serializer  = Todoserializer(data=data,context= {'request':request})
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message':"sucessfully register your task",
                'data':serializer.data
            },status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class TodooperationView(APIView):
    permission_classes = [IsAuthenticated]
    def get_task(self, user, pk):
        return get_object_or_404(Todo, user=user, pk=pk)
    

    def get(self,request,pk):

        # if someone is sending data in get method 
        if request.data:
            return Response({"error": "GET request should not contain a body."},
                        status=status.HTTP_400_BAD_REQUEST)
        
        task = self.get_task(request.user,pk)
        serializer = Todoserializer(task)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def put(self,request,pk):
        task = self.get_task(request.user,pk)
        serializer = Todoserializer(task,data = request.data ,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message':"sucessfully updated your task",
                'data':serializer.data
            },status=status.HTTP_200_OK) 
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self,request,pk):
        task = self.get_task(request.user,pk)
        task.delete()
        return Response({'message':'deleted'},status=status.HTTP_204_NO_CONTENT)
    

class UserregisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

class UserloginView(APIView):
    def post(self,request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            user = authenticate(username=username,password=password)

            if user is not None:
                token = get_tokens_for_user(user)
                return Response({'message': 'Login successful','token':token}, status=status.HTTP_200_OK)
            else:
                return Response({'message':'password doesnot match'},status=status.HTTP_401_UNAUTHORIZED)

        return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
        
