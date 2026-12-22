from django.shortcuts import render

# Create your views here.
def homepage(request):
    return render(request, 'index.html')

def read_news(request):
    return render(request, 'read_news.html')