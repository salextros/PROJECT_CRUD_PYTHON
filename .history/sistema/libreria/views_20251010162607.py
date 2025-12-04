from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def inicio(request):
    return HttpResponse("<h1>Hola, bienvenido Salextros</h1>.")
def  nosotros(request):
    return render(request, "paginas/nosotros.html")
def Libros(request):
    return render(request, "libros/index.html")