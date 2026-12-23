class Contoh:
    def __init__(self, nama):
        self.nama = nama
        print(f"Objek {self.nama} telah dibuat.")

    def __del__(self):
        print(f"Objek {self.nama} telah dihapus.")


def buat_objek():
    obj = Contoh("Objek2")
    print("Fungsi selesai.")
    return obj


# Memanggil fungsi dan menyimpan objek yang dikembalikan
objek_baru = buat_objek()
print(objek_baru.nama)  # Output: Objek2
