from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('index', views.index, name='index'),
    path('about', views.about, name='about'),
    path('applicant/<int:pk>/edit/', views.edit_applicant, name='edit_applicant'),
    path('applicant/<int:pk>/delete/', views.delete_applicant, name='delete_applicant'),
]