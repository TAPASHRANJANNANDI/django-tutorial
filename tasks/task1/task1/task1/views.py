from django.http import HttpResponse

def index(request): 
    return HttpResponse('''<a href="https://youtube.com/"> youtube <a>''' )
def facebook(request): 
    return HttpResponse('''<a href="https://facebook.com"> facebook</a>''')