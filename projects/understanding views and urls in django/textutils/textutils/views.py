# I have created this file.
from django.http import HttpResponse

def index(request): 
    return HttpResponse("hello")
def about(request):
    return HttpResponse("about")
def notes(request):
    with open("../1.txt", "r") as f:
      return HttpResponse(f"<h1>{f.read()}</h1>") 
