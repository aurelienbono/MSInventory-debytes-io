from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from ..models import  *
from ..serializers import *
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema

class ProductListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        tags=['Product'],
        summary='List all products',
        description='Returns a list of all products.',

        responses={
            200: ProductSerializer(many=True),
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        content = {"data":'Retrieve All products', 'data':serializer.data}
        return Response(data=content)

    @extend_schema(
        tags=['Product'],
        summary='Create a new product',
        description='Create a new product using the data provided.',
        request=ProductSerializer,
        responses={
            201: ProductSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            content = {"data":'Create a new product successfull', 'data':serializer.data}
            return Response(data=content, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class ProductDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, id):
        return get_object_or_404(Product, id=id)

    @extend_schema(
        tags=['Product'],
        summary='Return a product',
        description='Returns the details of a specific product by its ID.',
        responses={
            200: ProductSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def get(self, request, id):
        product = self.get_object(id)
        serializer = ProductSerializer(product)
        content = {"data":'Retrieve a products details', 'data':serializer.data}
        return Response(data=content)
        


    @extend_schema(
        tags=['Product'],
        summary='Update a product',
        description='Updates the information for an existing product.',
        request=ProductSerializer,
        responses={
            200: ProductSerializer,
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def put(self, request, id):
        product = self.get_object(id)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            content = {"data":'Update a product successfull', 'data':serializer.data}
            return Response(data=content)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        tags=['Product'],
        summary='Delete a product',
        description='Deletes a specific product by its ID.',
        responses={
            400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
            404: {'properties': {'Message': {'type': 'string', 'example': 'Object does not exist.'}}}
        }
    )
    def delete(self, request, id):
        product = self.get_object(id)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)