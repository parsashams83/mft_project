from django.urls import path
from .views import post_detail

urlpatterns = [
    path('detail/<int:pk>/', post_detail, name='post_detail'),
]
