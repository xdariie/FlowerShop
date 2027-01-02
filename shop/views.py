from django.shortcuts import render, get_object_or_404
from .models import Bouquet


def index(request):
    bouquets = Bouquet.objects.all()
    context = {"bouquets": bouquets}
    return render(request, "shop/index.html", context)

def bouquet_detail(request, bouquet_id):
    bouquet = get_object_or_404(Bouquet, id=bouquet_id)
    context = {"bouquet": bouquet}
    return render(request, "shop/bouquet_detail.html", context)