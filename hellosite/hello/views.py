from django.shortcuts import render
from . import views
# Create your views here.
from django.http import HttpResponse
def truong(request):
    #return HttpResponse('hello')
    return render(request, 'truong.html')

def home(request):
    #return HttpResponse('hello')
    return render(request, 'home.html')