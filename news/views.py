from django.shortcuts import render,redirect

from .models import Articles
from .forms import ArticleForm
# from .forms import GameForm
# from .forms import SongsForm

def news_home(request):

    news = Articles.objects.all()
    # games = Game.objects.all()
    # songs = Songs.objects.all()


    return render(request, 'news/news_home.html', {
        'news': news,
        # 'games': games,  # <--- Тепер HTML побачить змінну 'games'
        # 'songs': songs   # <--- Тепер HTML побачить змінну 'songs'
    })

def create(request):
    error=''
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('news_home')
        else:
            error="Invalid form"

    form = ArticleForm()
    data={
        'form': form,
        'error': error
    }
    return render(request, 'news/create.html')