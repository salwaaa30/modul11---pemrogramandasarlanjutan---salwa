from pathlib import Path


class PengelolaFile:
    def __init__(self, nama_file):
        file_path = Path(nama_file)
        if not file_path.is_absolute():
            file_path = Path(__file__).parent / file_path
        self.nama_file = str(file_path)
        self.file = open(file_path, "w", encoding="utf-8")
        print(f"File {file_path.name} dibuka untuk penulisan.")

    def tulis_data(self, data):
        self.file.write(data)
        print(f"Data '{data}' ditulis ke dalam file {Path(self.nama_file).name}.")

    def __del__(self):
        if hasattr(self, "file") and not self.file.closed:
            self.file.close()
            print(f"File {Path(self.nama_file).name} telah ditutup.")


# Membuat objek PengelolaFile
file_pengelola = PengelolaFile("output.txt")
file_pengelola.tulis_data("Adi Muhamad adalah Penulis data/file Ini.")

# Menghapus objek untuk menutup file
del file_pengelola
