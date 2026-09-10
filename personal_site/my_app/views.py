import requests

from django.shortcuts import render
from django.http import Http404
from .models import Project
from .forms import ProjectCreateForm
from django.views.generic import ListView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

#from .models import YourActivityModel
#from django.http import HttpResponse
#from django.template import loader

# Create your views here.

def home(request):
    return render(request, "home.html")

def about_me(request):
    return render(request, "about_me.html")

def hobbies(request):
    hobbies_introduction= """
    Along my life I have practiced many sports and I consider myself a sporty person. I say this because I need to do some excersice everyday
    otherwise I feel strange with me and I upset with myself. So I attempt to do some excercise everyday. It doesn't matter what type of sport
    even could be a walk outside. Next I listed some of the most important for me.
    """
    boxing_introduction= """
    Lastly I have been practicing boxing for two years and it has been the best decision of my life. I feel great with myself in all aspects of my
    life for instance:"""
    context= {"hobbies_introduction": hobbies_introduction, "boxing_introduction": boxing_introduction}
    return render(request, "hobbies.html", context)

class ProjectList(ListView):
    model= Project
    template_name="my_app/projects.html"
    context_object_name='projects'

class ProjectCreate(CreateView):
    model= Project
    template_name="my_app/new_project.html"
    form_class= ProjectCreateForm
    #def ProjectCreate(request):
    #    if request.method == "POST":
    #        newProject= Project()
    #        newProject.name=request.POST["name"]
    #        newProject.link=request.POST["link"]
    #        newProject.save()
    #    return render(request, "my_app/projects.html")

def contact(request):
    contacts=["joel.cm@outlook.com",
          "+52 56 56 86 58 80"
          ]
    context= {"contact": contacts}
    return render(request, "contact.html", context)