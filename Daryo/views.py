from django.http import HttpResponse

def non(request):
    return HttpResponse("hello non")

def sut(request):
    return HttpResponse("hello sut")

def asal(request):
    return HttpResponse("hello asal")

def guruch(request):
    return HttpResponse("hello guruch")

def shakar(request):
    return HttpResponse("hello shakar")