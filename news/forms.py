from .models import Articles
# from .models import Game
# from .models import Songs
from django.forms import ModelForm, TextInput, DateInput, Textarea


class ArticleForm(ModelForm):
    class Meta:
        model=Articles
        fields=['title','anons','full_text','data']

    widgets={
        'title':TextInput(attrs={'class':'form-control','placeholder':'Title'}),
        'anons': TextInput(attrs={'class': 'form-control', 'placeholder': 'Anons'}),
        'date': DateInput(attrs={'class': 'form-control',}),
        'full_text': Textarea(attrs={'class': 'form-control','placeholder':'Text of article',})
    },


# class GameForm(ModelForm):
#     class Meta:
#         model=Game
#         fields=['title','anons','full_text','data']
#
# class SongsForm(ModelForm):
#     class Meta:
#         model=Songs
#         fields=['title','anons','full_text','data']