from . import views
from django.urls import path

urlpatterns = [
    path('', views.note_list, name='note_list'),
    path('create/', views.note_create, name='note_create'),
    path('edit/<int:id>/', views.note_edit, name='note_edit'),
    path('delete/<int:id>/', views.note_delete, name='note_delete'),
    path('ai-comment/', views.ai_comment, name='ai_comment'),
]
