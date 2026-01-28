Fastprint Test Programmer — Django Project.
Aplikasi web berbasis Django untuk memenuhi kebutuhan Tes Programmer Fastprint, mencakup pengambilan data dari API eksternal, penyimpanan ke database, serta fitur CRUD lengkap dengan error handling.

Developer
Nama: Muchamad Nasrullah Syahbana
Stack: Python, Django, HTML
Database: SQLite (default Django ORM)

Tujuan Project.
Project ini dibuat untuk:
1. Mengambil data produk dari API Fastprint
2. Menyimpan data ke database lokal
3. Menampilkan data produk di web
4. Menyediakan fitur:
5. Tambah produk
6. Edit produk
7. Hapus produk
8. Tetap berjalan meskipun API eksternal error (fallback data)

Teknologi yang Digunakan:
1. Python 3.x
2. Django 5+
3. Requests
4. SQLite
5. HTML

Cara Menjalankan Project:
1. Clone repository
git clone https://github.com/MNazrull/fastprint-api-test.git
cd fastprint-test
2. Aktifkan virtual environment
venv\Scripts\activate
3. Install dependency
pip install django requests
4. Migrasi database
python manage.py makemigrations
python manage.py migrate
5. Fetch data dari API
python manage.py fetch_produk
6. Jalankan server
python manage.py runserver

Buka browser:
http://127.0.0.1:8000/

Error Handling API Jika API:
1. Timeout
2. Server down
3. Credential ditolak

Maka sistem otomatis:
1. Menggunakan fallback data lokal
2. Aplikasi tetap berjalan
3. CRUD tetap bisa digunakan

Catatan

API Fastprint saat pengujian terkadang mengembalikan error 400 / timeout, sehingga sistem dilengkapi fallback data agar aplikasi tetap berjalan stabil.