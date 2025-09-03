from django.urls import path
from . import views

urlpatterns = [
    path('', views.category_list, name="category_list"),
    path('create/', views.category_create, name="category_create"),
    path('<int:category_id>/', views.category_detail, name="category_detail"),
]
