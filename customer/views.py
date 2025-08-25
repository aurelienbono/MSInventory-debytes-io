from datetime import timedelta
from rest_framework.decorators import api_view , permission_classes , parser_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.request import Request
from .serializers import *
from core.models import *
from rest_framework import status
from django.utils.timezone import now
from core.tokens import * 
from drf_spectacular.utils import extend_schema
from .models import Customers


@extend_schema(
    tags=['Authentification'], 
    request=CustomersSerializer,
    responses={200: {'type': 'object', 'properties': {'Message': {'type': 'string'}}}}
)
@api_view(['POST'])
def register_customers(request:Request, *args, **kwargs) : 
    """Registers a new Customer by collecting their information."""

    Customers_data = request.data 
    
    serializer = CustomersSerializer(data = Customers_data)
    
    if serializer.is_valid(): 
        user = serializer.save() 
        
        
        content = {"Message":"User created successfully" ,
                    'Id':user.id, 
                   'Tokens':JWT().get_tokens_for_user(user), 
                   'UserType':"Customers", 
                   }
        
        return Response(data = content , status = status.HTTP_200_OK)
    else : 
        content = {"Message":serializer.errors}
        
        return Response(data = content , status = status.HTTP_400_BAD_REQUEST)


 
@extend_schema(
    tags=['Authentification'], 
    request={
        'application/json': {
             'properties': {
                'email': {'type': 'string', 'example': 'yourn.user.name@example.com'},
                'password': {'type': 'string', 'example': 'yourpassword'}
            }
        }
    },
    responses={
        200: {
            'properties': {
                'Message': {'type': 'string', 'example': 'User logged in successfully'},
                'Tokens': {
                    'properties': {
                        'access': {'type': 'string', 'example': 'access_token'},
                        'refresh': {'type': 'string', 'example': 'refresh_token'}
                    }
                }
            }
        },
        400: {'properties': {'Message': {'type': 'string', 'example': 'Incorrect password.'}}},
        404: {'properties': {'Message': {'type': 'string', 'example': 'User does not exist.'}}}
    }
)

@api_view(['POST'])
def login_customers(request:Request, *args, **kwargs) :
    """Handles Customers login by verifying their credentials."""

    Customers_data = request.data
    try : 
        user = Customers.objects.get(email = Customers_data['email'])
    except Exception : 
        
        content  = {"Message":"User does not exist"}
        return Response(data = content , status = status.HTTP_404_NOT_FOUND)
    
    if user.check_password(Customers_data['password']) :
        
        content = {"Message":"The user has successfully logged in" ,  'Id':user.id, "Tokens":JWT().get_tokens_for_user(user),  'UserType':"Customers", }
        
        return Response(data = content , status = status.HTTP_200_OK)
    else : 
        content = {"Message":"Wrong password"}
        
        return Response(data = content , status = status.HTTP_400_BAD_REQUEST)