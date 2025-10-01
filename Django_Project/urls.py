from django.contrib import admin
from django.urls import include,path
urlpatterns = [path('Sondage/' ,include('Sondage.urls')),
               path('Polls/' ,include('Sondage.urls')),
               path('PageIndex/' ,include('Sondage.urls')),
               path('admin/', admin.site.urls),]