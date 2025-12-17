from django.http import HttpResponse
from django.shortcuts import render
def index(request):
    return render(request, 'index.html')
def analyze(request):
    djtext = request.POST.get('text', 'default')
    purpose = ""
    message = ""
    if request.POST.get('option') == 'removepunc':
        purpose = "Remove Punctuation"
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = ""
        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char
        djtext = analyzed
        message = "Punctuations Removed Successfully"
    elif request.POST.get('option') == 'uppercase':
        purpose = "Change to Uppercase"
        analyzed = ""
        for char in djtext:
            analyzed = analyzed + char.upper()
        djtext = analyzed
        message = "Converted to Uppercase Successfully"
    elif request.POST.get('option') == 'removenewline':
        purpose = "Remove New Lines"
        analyzed = ""
        for char in djtext:
            if char != "\n" and char != "\r":
                analyzed = analyzed + char
        djtext = analyzed
        message = "New Lines Removed Successfully"
    elif request.POST.get('option') == 'removeextraspace':
        purpose = "Remove Extra Spaces"
        analyzed = ""
        for index, char in enumerate(djtext):
            if not (djtext[index] == " " and djtext[index + 1] == " "):
                analyzed = analyzed + char
        djtext = analyzed
        message = "Extra Spaces Removed Successfully"
    elif request.POST.get('option') == 'countchar':
        purpose = "Character Count"
        count = 0
        for char in djtext:
            if char != " " and char != "\n":
                count += 1
        djtext = str(count)
        message = "Character Counted Successfully"
    params = {'purpose': purpose, 'analyzed_text': djtext, 'message': message}
    return render(request, 'analyze.html', params)
def about(request):
    return HttpResponse("This is about page")
def contact(request):
    return HttpResponse("This is contact page")