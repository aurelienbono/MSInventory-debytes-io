from django.urls import path
from  . import views

urlpatterns = [
    # Produits
    path('products/', views.ProductListCreateAPIView.as_view(), name='product-list-create'),
    path('products/<str:id>/',views.ProductDetailAPIView.as_view(), name='product-detail'),
 

    path('locations/', views.LocationListCreateAPIView.as_view(), name='Location-list-create'),
    path('locations/<str:id>/',views.LocationDetailAPIView.as_view(), name='Location-detail'),


    path('stock-moves/', views.StockMoveListCreateAPIView.as_view(), name='stockmove-list-create'),
    path('stock-moves/<int:pk>/', views.StockMoveDetailAPIView.as_view(), name='stockmove-detail'),

 
]
