from django.core.management.base import BaseCommand
from produk.services import fetch_produk_api
from produk.models import Produk, Kategori, Status


class Command(BaseCommand):
    help = "Fetch produk dari API Fastprint dan simpan ke database"

    def handle(self, *args, **kwargs):
        data = fetch_produk_api()

        for item in data['data']:
            kategori, _ = Kategori.objects.get_or_create(
                id=item['kategori'],
                defaults={'nama_kategori': f"Kategori {item['kategori']}"}
            )

            status, _ = Status.objects.get_or_create(
                id=item['status'],
                defaults={'nama_status': "Bisa Dijual" if item['status'] == 1 else "Tidak Dijual"}
            )

            Produk.objects.update_or_create(
                id=item['id_produk'],
                defaults={
                    'nama_produk': item['nama_produk'],
                    'harga': item['harga'],
                    'kategori': kategori,
                    'status': status,
                }
            )

        self.stdout.write(self.style.SUCCESS("✅ Data produk berhasil diambil & disimpan"))
