from django.urls import path
from . import views
urlpatterns = [path("", views.index, name="index"),
               path('testGabarit1', views.ViewGabarit1),
               path('testGabarit2', views.ViewGabarit2),]
