from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import UserSettings
from . serializers import UserSettingsSerializer

@api_view(['GET'])
def get_user_settings(request):
    try:
        settings_obj, created = UserSettings.objects.get_or_create(
            user=request.user
        )

        serializer = UserSettingsSerializer(settings_obj)
        return Response({
            'message': 'User settings retrieved successfully',
            'data': serializer.data
        })
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to retrieve user settings'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



@api_view(['PUT'])
def update_user_settings(request):
    try:
        settings_obj, _ = UserSettings.objects.get_or_create(
            user=request.user
        )

        serializer = UserSettingsSerializer(
            settings_obj,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            'message': 'User settings updated successfully',
            'data': serializer.data
        })
    except Exception as e:
        return Response({
            'error': str(e),
            'message': 'Failed to update settings'
        }, status=status.HTTP_400_BAD_REQUEST)


