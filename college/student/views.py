# from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

# def home(request):
#     return HttpResponse("<h1>Welcome to the Student Home Page!</h1> \n <p>This is the student home page of the college website.</p>")

# def about(request):
#     return HttpResponse("This is the Student About Page!")

# def contactus(request):
#     return HttpResponse("This is the Student Contact Us Page!")

# def student(request, id):
#     return HttpResponse(f"Student ID: {id}")

# def studentname(request, name):
#     return HttpResponse(f"Student Name: {name}")