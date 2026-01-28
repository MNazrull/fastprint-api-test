from django.shortcuts import render, redirect, get_object_or_404
from .models import Produk
from .forms import ProdukForm


def produk_list(request):
    produks = Produk.objects.all()
    return render(request, "produk/index.html", {"produks": produks})


def produk_add(request):
    if request.method == "POST":
        form = ProdukForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("produk_list")
    else:
        form = ProdukForm()
    return render(request, "produk/form.html", {"form": form})


def produk_delete(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    produk.delete()
    return redirect("produk_list")
