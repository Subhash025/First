from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1 style="color: yellow;">MS Dhoni is the captain of csk</h1>')

def vicecaptain(request):
    return HttpResponse('<h1 style="color:yellow;">RituRaj is the vicecaptain of csk</h1>')
    
