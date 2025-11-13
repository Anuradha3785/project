from turtle import home
from django.urls import path
from . import views
from .import forms

urlpatterns = [
    path('', home, name='home'),  # home page of students app
]

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.create_student, name='add_student'),
    path('edit/<int:pk>/', views.edit_student, name='edit_student'),
    path('delete/<int:pk>/', views.delete_student, name='delete_student'),
    #API VIEWS
    path('api/students/', views.student_list_api, name='student_list_api'),
    path('api/students/<int:pk>/', views.student_detail_api, name='student_detail_api'),
]
