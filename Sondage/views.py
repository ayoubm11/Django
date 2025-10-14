from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
from django.http import HttpResponse

def ViewGabarit1(request):
    ch="Bonjour tout le monde"
    I=2024
    R=3.14

    template = loader.get_template('Sondage/gabarit1.html')
    context = {'MaChaine':ch, 'MonInt':I, 'MonReel':R}
    return HttpResponse(template.render(context, request))
def index(request):
    return HttpResponse("Bonjour, bienvenue sur le site des sondages")