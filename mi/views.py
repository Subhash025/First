from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse('Rohit Sharma is captain of MI')
    
