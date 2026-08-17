from django.urls import path
from .views import Product_List

app_name='products'

urlpatterns = [
    path('',Product_List.as_view(),name='product_list'),
]
