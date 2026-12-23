from pathlib import Path


class FileManager:
    def __init__(self, file_name):
        file_path = Path(file_name)
        if not file_path.is_absolute():
            file_path = Path(__file__).parent / file_path
        self.file_name = str(file_path)
        self.file = open(file_path, "w", encoding="utf-8")
        print(f"File {file_path.name} dibuka.")

    def write_data(self, data):
        self.file.write(data)

    def __del__(self):
        if hasattr(self, "file") and not self.file.closed:
            self.file.close()
            print(f"File {Path(self.file_name).name} ditutup.")


# Menggunakan FileManager
file_mgr = FileManager("contoh.txt")
file_mgr.write_data("Ini adalah contoh data.\n")
# Ketika file_mgr dihapus, destructor akan menutup file
del file_mgr
