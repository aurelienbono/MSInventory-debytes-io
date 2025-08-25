
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from ..models import  *
from ..serializers import *
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema

class StockMoveListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=['StockMove'],
        summary='List all StockMoves',
        description='Returns a list of all StockMoves.',

        responses={
            200: StockMoveSerializer(many=True),
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )

    def get(self, request):
        moves = StockMove.objects.all()
        serializer = StockMoveSerializer(moves, many=True)
        return Response(serializer.data)

    
    @extend_schema(
        tags=['StockMove'],
        summary='Create a new StockMove',
        description='Create a new StockMove using the data provided.',
        request=StockMoveSerializer,
        responses={
            201: StockMoveSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )

    def post(self, request):
        serializer = StockMoveSerializer(data=request.data)
        if serializer.is_valid():
            try:
                stock_move = serializer.save()
                return Response(StockMoveSerializer(stock_move).data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StockMoveDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(StockMove, pk=pk)

    @extend_schema(
        tags=['StockMove'],
        summary='Return a StockMove',
        description='Returns the details of a specific StockMove by its ID.',
        responses={
            200: StockMoveSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )

    def get(self, request, pk):
        move = self.get_object(pk)
        serializer = StockMoveSerializer(move)
        return Response(serializer.data)

    
    @extend_schema(
        tags=['StockMove'],
        summary='Update a StockMove',
        description='Updates the information for an existing StockMove.',
        request=StockMoveSerializer,
        responses={
            200: StockMoveSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )

    def put(self, request, pk):
        move = self.get_object(pk)
        serializer = StockMoveSerializer(move, data=request.data, partial=True)
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        tags=['StockMove'],
        summary='Delete a StockMove',
        description='Deletes a specific StockMove by its ID.',
        responses={
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def delete(self, request, pk):
        move = self.get_object(pk)
        move.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
