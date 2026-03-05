from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView

from app.product.serializers import (
    TodoSerializers, TodoCreateSerializers
)
from app.product.models import Todo


class TodoAPIView(ListAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializers

    def post(self, request):
        serializer = TodoCreateSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

class TodoCreateAPIView(CreateAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializers
    


class TodoRetrieveAPIView(RetrieveAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializers

class TodoUpdateAPIView(UpdateAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializers

class TodoDeleteAPIView(DestroyAPIView):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializers
