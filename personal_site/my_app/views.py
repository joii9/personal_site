from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# Create your views here.

def home(request):
    context= {"name": "Joel Carbajal Muñoz"}
    template= loader.get_template("home.html")
    return HttpResponse(template.render(context))

def about_me(request):
    context= {"name": "Joel Carbajal Muñoz"}
    template=loader.get_template("about_me.html")
    return HttpResponse(template.render(context))