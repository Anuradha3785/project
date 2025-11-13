from django.urls import path
from . import views

urlpatterns = [
    # ---------- Teacher Frontend URLs ----------
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teachers/add/', views.teacher_create, name='teacher_create'),
    path('teachers/<int:pk>/edit/', views.teacher_update, name='teacher_update'),
    path('teachers/<int:pk>/delete/', views.teacher_delete, name='teacher_delete'),

    # ---------- Non-Teaching Frontend URLs ----------
    path('staff/', views.staff_list, name='staff_list'),
    path('staff/add/', views.staff_create, name='staff_create'),
    path('staff/<int:pk>/edit/', views.staff_update, name='staff_update'),
    path('staff/<int:pk>/delete/', views.staff_delete, name='staff_delete'),

    # ---------- Teacher API URLs ----------
    path('api/teachers/', views.teacher_list_api, name='teacher_list_api'),
    path('api/teachers/<int:pk>/', views.teacher_detail_api, name='teacher_detail_api'),

    # ---------- Non-Teaching API URLs ----------
    path('api/staff/', views.staff_list_api, name='staff_list_api'),
    path('api/staff/<int:pk>/', views.staff_detail_api, name='staff_detail_api'),
]
