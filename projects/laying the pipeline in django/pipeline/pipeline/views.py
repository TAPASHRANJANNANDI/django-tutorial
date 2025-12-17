from django.http import HttpResponse

def index(request): 
    return HttpResponse('''Hello <a href="removepunc/"><button> removepunc</button></a> 
                        <a href="capitalizefirst/"><button>capitalize first</button></a>
                        <a href="newlineremove/"><button>new line remove</button></a>
                        <a href="spaceremove/"><button> space remove</button></a>
                        <a href="charcount/"><button> char count </button></a>
                        ''') 
# def back(request):
#     return HttpResponse('''<a href="/">home</a>''')
def removepunc(request):
    return HttpResponse('''removepunc <a href="/"><button> back</button></a>''')
def capitalizefirst(request):
    return HttpResponse('''capitalize first <a href="/"><button> back</button></a>''')
def newlineremove(request):
    return HttpResponse('''new line remove <a href="/"><button> back</button></a>''')
def spaceremove(request):
    return HttpResponse('''space remove  <a href="/"><button> back</button></a>''')
def charcount(request):
    return HttpResponse('''char count <a href="/"><button>back</button></a> ''')