"""
URL configuration for primuldjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.http import HttpResponse

def functie_view(request):
    return HttpResponse('Prima mea functie de raspuns')


def joke_view(request):
    return HttpResponse('<h1>Being a self-taught developer is almost the same as being a cut neck chicken because you have no sense of direction in the beginning.</h1>')

import requests

def new_joke_view(request):
    response = requests.get("https://v2.jokeapi.dev/joke/Programming")
    json_response = response.json()
    return HttpResponse(f'<h1> {json_response.get("joke") or json_response.get("setup") + "\n"+ json_response.get("delivery")}</h1>')

urlpatterns = [
    path('admin/', admin.site.urls),
    # http://127.0.0.1:8000/cale
    path('cale/', functie_view),
    path('gluma/', joke_view),
    path('glumanoua/', new_joke_view),

]
