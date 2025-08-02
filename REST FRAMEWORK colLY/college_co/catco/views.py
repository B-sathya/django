from django.shortcuts import render
from django.db.models.signals import post_save
from django.dispatch import receiver
# Create your views here.
from rest_framework import viewsets
from .models import Department, Course
from .serializers import DepartmentSerializer, CourseSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

@receiver(post_save, sender=Course)  # <- Connect this signal to User model
def welcome_message(sender, instance, created, **kwargs):  # <- This function runs after a User is saved
    if created:  # Only on first-time creation
        print(f"🎉 Welcome!")  # Do something cool


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def test_view(request):
    return Response({
        "message": "You're authenticated!",
        "user": request.user.username
    })