from django.http import HttpResponse
from django.shortcuts import render , redirect
#  path('' , views.index , name="index"),
#     # path('back' , views.back , name="back")
#     path('removepunc' , views.removepunc, name="removepunc"),
#     path('capitalizefirst' , views.capitalizefirst,name="capitalizefirst"),
#     path('newlineremove' , views.newlineremove,name="newlineremove"),
#     path('spaceremove' , views.spaceremove ,name="spaceremove"),
    # path('charcount/' , views.charcount , name="charcount")
def index(request): 
    # making parameters to pass to html file
    params = {"name": "Tapash", "location": "India"}
    return render(request , 'index.html', params)
def analyze(request):
    djtext = request.GET.get('text' , 'off')
    print(djtext)
    if request.GET.get('removepunc' , 'off') == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        refined_text = ""
        for char in djtext:
            if char not in punctuations:
                refined_text = refined_text + char
        params = {'purpose': 'Remove Punctuation' , 'refined_text': refined_text}
        return render(request , 'analyze.html' , params)
    elif request.GET.get('fullcaps' , 'off') == "on":
        refined_text = ""
        for char in djtext:
            refined_text = refined_text + char.upper()
        params = {'purpose': 'Change to Uppercase' , 'refined_text': refined_text}
        return render(request , 'analyze.html' , params)
    elif request.GET.get('newlineremover' , 'off') == "on":
        refined_text = ""
        for char in djtext:
            if char != "\n" and char != "\r":
                refined_text = refined_text + char
        params = {'purpose': 'Remove New Lines' , 'refined_text': refined_text}
        return render(request , 'analyze.html' , params)
    elif request.GET.get('extraspaceremover' , 'off') == "on":
        refined_text = ""
        for index , char in enumerate(djtext):
            if not (djtext[index] == " " and djtext[index + 1] == " "):
                refined_text = refined_text + char
        params = {'purpose': 'Remove Extra Spaces' , 'refined_text': refined_text}
        return render(request , 'analyze.html' , params)
    elif request.GET.get('charcount' , 'off') == "on":
        count = 0
        for char in djtext:
            if char != " " and char != "\n":
                count += 1
        params = {'purpose': 'Character Count' , 'refined_text': f'The number of characters is {count}'}
        return render(request , 'analyze.html' , params)
    else:
       return redirect('/')

    