from django.shortcuts import render


def index(request):
    data={
        'title':"main page"
    }
    return render(request,'produts/index.html',data)

def about(request):
    return render(request,'produts/about.html')



