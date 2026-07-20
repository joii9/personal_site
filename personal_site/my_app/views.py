from django.shortcuts import render
from django.http import Http404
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
  raise Http404()


def contact(request):
    contacts=["joel.cm@outlook.com",
          "+52 56 56 86 58 80"
          ]
    context= {"name": "Joel Carbajal Muñoz", "contact": contacts}
    #template=loader.get_template("hobbies.html")
    return render(request, "contact.html", context)