from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from ..models import  *
from ..serializers import *
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema



class InventoryLevelListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=['Inventory Level'],
        summary='List all Inventory Levels',
        description='Returns a list of all Inventory Levels.',

        responses={
            200: InventoryLevelSerializer(many=True),
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def get(self, request):
        levels = InventoryLevel.objects.all()
        serializer = InventoryLevelSerializer(levels, many=True)
        return Response(serializer.data)

class InventoryLevelDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get_object(self, id):
        return get_object_or_404(InventoryLevel, id=id)

    @extend_schema(
        tags=['Inventory Level'],
        summary='Return a Inventory Level',
        description='Returns the details of a specific Inventory Level by its ID.',
        responses={
            200: InventoryLevelSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )

    
    def get(self, request, id):
        level = self.get_object(id)
        serializer = InventoryLevelSerializer(level)
        return Response(serializer.data)