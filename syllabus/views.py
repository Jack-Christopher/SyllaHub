from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    # just return heelo world for now
    return HttpResponse("Hello, world. You're at the syllabus index.")
