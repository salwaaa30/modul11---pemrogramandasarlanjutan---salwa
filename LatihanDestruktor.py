class KoneksiDatabase:
    def __init__(self):
        self.koneksi = "Terhubung ke database"
        print(self.koneksi)

    def __del__(self):
        print("Koneksi database ditutup.")

# Membuat objek KoneksiDatabase
koneksi = KoneksiDatabase()

# Menghapus objek secara eksplisit
del koneksi
