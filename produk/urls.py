from django.urls import path
from . import views

urlpatterns = [
    path("", views.produk_list, name="produk_list"),
    path("add/", views.produk_add, name="produk_add"),
    path("delete/<int:pk>/", views.produk_delete, name="produk_delete"),
]
