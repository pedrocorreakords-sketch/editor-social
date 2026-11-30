from django.conf import settings
from django.db import models


class Campaign(models.Model):
    name = models.CharField('nome da campanha', max_length=160)
    subject = models.CharField('assunto', max_length=240)
    audience = models.CharField('público', max_length=240)
    goal = models.TextField('objetivo', max_length=2000)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-pk']


class Channel(models.Model):
    slug = models.SlugField(primary_key=True)
    label = models.CharField(max_length=80)

    class Meta:
        ordering = ['label']

    def __str__(self):
        return self.label


class Project(models.Model):
    class Kind(models.TextChoices):
        VIDEO = 'video', 'Vídeo'
        IMAGE = 'image', 'Imagem (capa ou post)'

    campaign = models.ForeignKey(Campaign, related_name='projects', on_delete=models.CASCADE)
    name = models.CharField('nome do projeto', max_length=160)
    kind = models.CharField('tipo de peça', max_length=10, choices=Kind.choices)
    channels = models.ManyToManyField(Channel, verbose_name='canais')
    ratios = models.JSONField('proporções', default=list)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-pk']
