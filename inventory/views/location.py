from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from ..models import  *
from ..serializers import *
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema

class LocationListCreateAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @extend_schema(
        tags=['Location'],
        summary='List all Locations',
        description='Returns a list of all Locations.',

        responses={
            200: LocationSerializer(many=True),
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def get(self, request):
        Locations = Location.objects.all()
        serializer = LocationSerializer(Locations, many=True)
        content = {"data":'Retrieve All Locations', 'data':serializer.data}
        return Response(data=content)

    @extend_schema(
        tags=['Location'],
        summary='Create a new Location',
        description='Create a new Location using the data provided.',
        request=LocationSerializer,
        responses={
            201: LocationSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def post(self, request):
        serializer = LocationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            content = {"data":'Create a new Location successfull', 'data':serializer.data}
            return Response(data=content, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LocationDetailAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, id):
        return get_object_or_404(Location, id=id)

    @extend_schema(
        tags=['Location'],
        summary='Return a Location',
        description='Returns the details of a specific Location by its ID.',
        responses={
            200: LocationSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def get(self, request, id):
        Location = self.get_object(id)
        serializer = LocationSerializer(Location)
        content = {"data":'Retrieve a Locations details', 'data':serializer.data}
        return Response(data=content)
        


    @extend_schema(
        tags=['Location'],
        summary='Update a Location',
        description='Updates the information for an existing Location.',
        request=LocationSerializer,
        responses={
            200: LocationSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def put(self, request, id):
        Location = self.get_object(id)
        serializer = LocationSerializer(Location, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            content = {"data":'Update a Location successfull', 'data':serializer.data}
            return Response(data=content)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        tags=['Location'],
        summary='Delete a Location',
        description='Deletes a specific Location by its ID.',
        responses={
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def delete(self, request, id):
        Location = self.get_object(id)
        Location.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)