from django.urls import path
from . import views

urlpatterns = [
    path('member_info/', views.member_info),
    path('receive_data/', views.receive_data),
]
