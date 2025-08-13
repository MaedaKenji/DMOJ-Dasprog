from django.shortcuts import render
from django.http import HttpResponse

def about_view(request):
    return render(request, "about.html")

def loaderio_verification(request):
    return HttpResponse("loaderio-44990ba2e0a7384333bdf1f158fd79ab", content_type="text/plain")