from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def inicio(request):
    return render(request, "paginas/inicio")
def  nosotros(request):
    return render(request, "paginas/nosotros.html")
def Libros(request):
    return render(request, "libros/index.html")