from django.http import HttpResponse
from django.shortcuts import render

def index(request): 
    return render(request , "index.html")
def analyze(request):
    djtext = request.GET.get('text' , 'default')
    remove_punc = djtext
    fullcaps = djtext
    line_remover = djtext
    space_remover = djtext
    charecter = 0
    
    if request.GET.get('removepunc' , 'off') == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        word = ""
        for char in djtext:
            if char not in punctuations:
                word = word + char
        remove_punc = word
    if request.GET.get('fullcaps' , 'off') == "on":
        word = ""
        for char in djtext:
            word = word + char.upper()
        fullcaps = word
    if request.GET.get('newlineremover' , 'off') == "on":
        word = ""
        for char in djtext:
            if char != "\n" and char != "\r":
                word = word + char
        line_remover = word
    if request.GET.get('extraspaceremover' , 'off') == "on":
        word = ""
        for index , char in enumerate(djtext):
            if index == len(djtext) - 1 or not(djtext[index] == " " and djtext[index + 1] == " "):
                word = word + char
        space_remover = word
    if request.GET.get('charcount' , 'off') == "on":
        charcount = len(djtext)
        charecter = charcount
    param = {'remove_punc': remove_punc , 'fullcaps': fullcaps , 'line_remover': line_remover , 'space_remover': space_remover , 'charcount': charecter}
    return render(request, "analyze.html" , param)