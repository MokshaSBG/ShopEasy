from django.shortcuts import render
from .models import Products

# Create your views here.
def Home(request):
    return render(request,'index.html')

def Products(request):
    return render(request,'products.html')