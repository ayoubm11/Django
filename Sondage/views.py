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

def ViewGabarit2(request):
    L=[2024, "Developpement Informatique","Master ISI"]
    template = loader.get_template('Sondage/gabarit2.html')
    context = {'info':L}
    return HttpResponse(template.render(context, request))

def ViewGabarit3(request):
    import random as rd
    Alea=[rd.randint(1,6) for i in range(10)]
    L=[100,200,300,400,500,600,700,800,900,1000]
    L.reverse()
    ch="Bonjour tout le monde"
    ventes = {"Amine": 14, "Ayoub": 22, "Taha":15}
    template=loader.get_template("Sondage/gabarit3.html")
    context = {'DictVent':ventes, 'maListe':L, 'maChaine':ch, "AleatoireListe":Alea}
    return HttpResponse(template.render(context, request))

def index(request):
    return HttpResponse("Bonjour, bienvenue sur le site des sondages")