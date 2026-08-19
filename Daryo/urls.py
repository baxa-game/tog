from django.urls import path

from .views import non, sut, asal, guruch, shakar

urlpatterns = [
    path('non/', non),
    path('sut/', sut),
    path('asal/', asal),
    path('guruch/', guruch),
    path('shakar/', shakar),
]