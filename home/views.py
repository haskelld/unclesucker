from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'home/index.html')
def heretics(request):
    return render(request, 'home/heretics.html')
def grifters(request):
    return render(request, 'home/grifters.html')
def punks(request):
    return render(request, 'home/punks.html')
def nerds(request):
    return render(request, 'home/nerds.html')
def pedos(request):
    return render(request, 'home/pedos.html')
def fascists(request):
    return render(request, 'home/fascists.html')
def moneychangers(request):
    return render(request, 'home/moneychangers.html')