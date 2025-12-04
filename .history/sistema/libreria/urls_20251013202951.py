from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'), 
    path('nosotros/', views.nosotros, name='nosotros'),
    path('libros/', views.Libros, name='libros'), 
    path('libros/crear', views.crear, name='crear'),
    
    
    
]    
