from django.urls import path

from .views import gul, barg, daraxt, meva, urug

urlpatterns = [
    path('gul/', gul),
    path('barg/', barg),
    path('daraxt/', daraxt),
    path('meva/', meva),
    path('urug/', urug),
]