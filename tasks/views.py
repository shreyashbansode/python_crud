from email import message
from pkgutil import get_data

from django.db.migrations import serializer
from django.shortcuts import render,get_object_or_404
from .models import Task
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import TaskSerializer
# Create your views here.

# @api_view(['POST'])
# def add_task(request):
#     if request.method == 'POST':
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#         return Response({'message': 'Task added successfully'}, status=status.HTTP_201_CREATED)
   
#     return Response(
#         serializer.errors,
#         status=status.HTTP_400_BAD_REQUEST
#     )

# @api_view(['GET'])
# def get_task(request):
#     get_data = Task.objects.all().order_by('-created_at')
#     serializer = TaskSerializer(get_data, many=True)
#     if not serializer.data:
#         return Response({'message': 'No tasks found'}, status=status.HTTP_404_NOT_FOUND)    
#     return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['GET'])
def get_task_by_id(request,pk):
    get_data = Task.objects.get(id=pk)
    serializer = TaskSerializer(get_data)
    if not serializer.data:
        return Response({'message': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['PUT'])
def update_task(request,pk):
    try:
        get_data = Task.objects.get(id=pk)
        serializer = TaskSerializer(get_data, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'success': True, 'message': 'Task updated successfully'}, status=status.HTTP_200_OK)
       
    except Task.DoesNotExist:
        return Response({'message': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_task(request,pk):
    try:
        get_data = Task.objects.get(id=pk)
        get_data.delete()
        return Response({'success': True, 'message': 'Task deleted successfully'}, status=status.HTTP_200_OK)   
    except Task.DoesNotExist:
        return Response({'message': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)   





@api_view(['POST'])
def add_task(request):
    try:
        serializer_data = TaskSerializer(data=request.data)

        if serializer_data.is_valid():
            serializer_data.save()

            return Response(
                {
                    'message': 'Task added successfully',
                    'data': serializer_data.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                'message': 'Body Is Invalid',
                'errors': serializer_data.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Exception as e:
        return Response(
            {
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def get_task(request):
    try:
        get_data = Task.objects.all().order_by('-created_at')

        if not get_data:
            return Response({
                'message': 'No tasks found'
            },status=status.HTTP_404_NOT_FOUND)
        serializer = TaskSerializer(get_data,many=True)
        return Response({
            'message': 'Tasks fetched successfully',
            'data': serializer.data
        })
    except Exception as e:
        return Response(
            {
                'message': str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )