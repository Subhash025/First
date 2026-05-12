from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse('King Kohli is captain of Rcb')
def vicecaptain(reqest):
    return HttpResponse('..... is vicecaptin of Rcb')
    
