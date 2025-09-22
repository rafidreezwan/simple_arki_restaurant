
from django.shortcuts import render
from menu.models import MenuItem

def home(request):
    featured = MenuItem.objects.filter(is_signature=True)[:6]
    return render(request, 'pages/home.html', {'featured': featured})

def about(request):
    return render(request, 'pages/about.html')

def contact(request):
    return render(request, 'pages/contact.html')
