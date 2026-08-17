from django.urls import path
from .views import Product_List,Product_Detail

app_name='products'

urlpatterns = [
    path('',Product_List.as_view(),name='product_list'),
    path('<slug:slug>',Product_Detail.as_view(),name='product_detail'),
]
