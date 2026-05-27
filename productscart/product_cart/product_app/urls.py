from django.contrib import admin
from django.urls import path
from .views import add_product, view_all_product, delete_by_id, add_to_cart ,delete_from_cart

#http://127.0.0.1:8000//product/delete_by_id/

urlpatterns = [
    path('Add/',add_product),
    path('View/',view_all_product),
    path('delete_by_id/<int:product_id>',delete_by_id,name='delete_by_id'),
    path('add_to_cart/<int:product_id>',add_to_cart,name='add_to_cart'),
    path('delete_from_cart/<int:product_id>',delete_from_cart,name='delete_from_cart'),
]