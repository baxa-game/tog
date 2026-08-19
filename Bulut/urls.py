from django.urls import path

from .views import uy, bog, maktab, bozor, park

urlpatterns = [
    path('uy/', uy),
    path('bog/', bog),
    path('maktab/', maktab),
    path('bozor/', bozor),
    path('park/', park),
]