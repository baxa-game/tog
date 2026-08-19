from django.urls import path

from .views import ruchka, qalam, kitob, daftar, chizgich

urlpatterns = [
    path('ruchka/', ruchka),
    path('qalam/', qalam),
    path('kitob/', kitob),
    path('daftar/', daftar),
    path('chizgich/', chizgich),
]