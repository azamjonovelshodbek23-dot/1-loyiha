from django.shortcuts import render, redirect

from asosiy.forms import MashinaForm
from asosiy.models import *

def home(request):
    tur = Tur.objects.all()
    mashina = Mashina.objects.all()
    context = {
        'turlar': tur,
        'mashinalar': mashina
    }
    return render(request, "index.html", context)

def mashina(request, pk):
    tur = Tur.objects.get(id=pk)
    mashina = Mashina.objects.filter(tur=tur)
    turlar = Tur.objects.all()
    context = {
        "turlar": turlar,
        "mashinalar": mashina
    }
    return render(request, "index.html", context)

def mashina_qoshish(request):
    form = MashinaForm
    if request.method == "POST":
        form = MashinaForm(request.POST, request.FILES)
        if form.is_valid():
            form = form.save(commit=False)
            form.save()
            return redirect("home")
    context = {
        "form": form
    }
    return render(request, "form.html", context)