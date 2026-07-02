from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_resume, name='create_resume'),
    path('pdf/<int:resume_id>/', views.resume_pdf, name='resume_pdf'),
    path('preview/<int:resume_id>/', views.resume_preview, name='resume_preview'),
]
