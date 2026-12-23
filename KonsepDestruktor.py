class Contoh:
    def __init__(self, nama):
        self.nama = nama
        print(f"Objek {self.nama} telah dibuat.")
    
    def __del__(self):
        print(f"Objek {self.nama} telah dihapus.")
        
# Membuat objek
obj = Contoh("Objek1")

# Menghapus objek secara eksplisit
del obj
