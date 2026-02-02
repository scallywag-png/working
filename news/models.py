from django.db import models

class Articles(models.Model):
    title = models.CharField('Name', max_length=100)
    anons = models.CharField('Anons', max_length=250)
    full_text = models.TextField('State')
    data = models.DateTimeField('Date of publication')


    def __str__(self):
        return self.title


    class Meta:
        verbose_name = 'News Article'
        verbose_name_plural = 'News Articles'


