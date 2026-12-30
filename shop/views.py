from django.shortcuts import render
from .models import Bouquet


def index(request):
    bouquets = Bouquet.objects.all()
    context = {"bouquets": bouquets}
    return render(request, "shop/index.html", context)