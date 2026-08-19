from django.urls import path

from .views import uy, eshik, deraza, xona, tom

urlpatterns = [
    path('uy/', uy),
    path('eshik/', eshik),
    path('deraza/', deraza),
    path('xona/', xona),
    path('tom/', tom),
]