from django.shortcuts import render
from django.http import Http404
import requests
#from .models import YourActivityModel
#from django.http import HttpResponse
#from django.template import loader

# Create your views here.

def home(request):
    context= {"name": "Joel Carbajal Muñoz"}
    #template= loader.get_template("home.html")
    return render(request, "home.html", context)

def about_me(request):
    context= {"name": "Joel Carbajal Muñoz"}
    #template=loader.get_template("about_me.html")
    return render(request, "about_me.html", context)

def hobbies(request):
    hobbies_introduction= """
    Along my life I have practiced many sports and I consider myself a sporty person. I say this because I need to do some excersice everyday
    otherwise I feel strange with me and I upset with myself. So I attempt to do some excercise everyday. It doesn't matter what type of sport
    even could be a walk outside. Next I listed some of the most important for me.
    """
    boxing_introduction= """
    Lastly I have been practicing boxing for two years and it has been the best decision of my life. I feel great with myself in all aspects of my
    life for instance:"""
    context= {"name": "Joel Carbajal Muñoz", "hobbies_introduction": hobbies_introduction, "boxing_introduction": boxing_introduction}
    #template=loader.get_template("hobbies.html")
    return render(request, "hobbies.html", context)

def projects(request):
    
    projects_intro1="""
    I have worked in many projects and I have generated
    """
    projects_intro2="""
    with my important notes about those projects and even I am going to share with you some of the most important projects in this page. 
    Including this web page that was developed with Django framework.   
    """
    info_projects=[
    ["regex", "https://github.com/joii9/regex/blob/main/ex%20Regex.ipynb"], 
    ["lists", "https://github.com/joii9/lists/blob/main/LISTAS.ipynb"], 
    ["watchdog", "https://github.com/joii9/watchdog/blob/main/watchdog.ipynb"], 
    ["pandas", "https://github.com/joii9/pandas"], 
    ["messaging_two_hosts", "https://github.com/joii9/messaging_two_hosts"],
    ["cal_files", "https://github.com/joii9/cal_files"],
    ["Learning_VB", "https://github.com/joii9/Learning_VB"],
    ["tracking_satellites", "https://github.com/joii9/tracking_satellites"],
    ["Object-Oriented_Programming", "https://github.com/joii9/Object-Oriented-Programming"],
    ["pyqt", "https://github.com/joii9/pyqt"],
    ["logs_generator", "https://github.com/joii9/logs_generator"],
    ["script_izengcds1", "https://github.com/joii9/script_izengcds1"],
    ["GUI_bita", "https://github.com/joii9/GUI_bita"],
    ["Nave_Espacial", "https://github.com/joii9/Nave_Espacial"],
    ["Django", "https://github.com/joii9/Django"],
    ["SQL", "https://github.com/joii9/SQL/blob/main/SQL.ipynb"],
    ["HTML", "https://github.com/joii9/HTML"],
    ["automated_fill", "https://github.com/joii9/automated_fill"],
    ["git_practiced", "https://github.com/joii9/git_practice"]
    ]
    context= {"name": "Joel Carbajal Muñoz", "projects_intro1": projects_intro1, "projects_intro2": projects_intro2, 
    "info_projects": info_projects}
    return render(request, "projects.html", context)


def contact(request):
    contacts=["joel.cm@outlook.com",
          "+52 56 56 86 58 80"
          ]
    context= {"name": "Joel Carbajal Muñoz", "contact": contacts}
    #template=loader.get_template("hobbies.html")
    return render(request, "contact.html", context)