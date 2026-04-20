from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hello(request):
    return HttpResponse ('Hello World')

def home(request):
    name = 'fool'
    skills = ['python', 'jS' , 'node' , 'C++']
    return render(request,'home.html',{
        'name': name,
        'skills' : skills
        })