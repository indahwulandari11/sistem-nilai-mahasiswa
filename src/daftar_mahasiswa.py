class DaftarMahasiswa:
    """Mengelola kumpulan mahasiswa dengan dictionary (kunci: NIM)."""

    def __init__(self):
        self.__data = {}

    def tambah(self, mahasiswa):
        nim = mahasiswa.get_nim()
        if nim in self.__data:
            raise ValueError("NIM sudah terdaftar")
        self.__data[nim] = mahasiswa

    def cari(self, nim):
        if nim not in self.__data:
            raise LookupError("Mahasiswa dengan NIM tersebut tidak ditemukan")
        return self.__data[nim]

    def hapus(self, nim):
        if nim not in self.__data:
            raise LookupError("Mahasiswa dengan NIM tersebut tidak ditemukan")
        del self.__data[nim]

    def semua(self):
        return list(self.__data.values())

    def rata_rata_kelas(self):
        if len(self.__data) == 0:
            return 0
        total = 0
        for mhs in self.__data.values():
            total += mhs.hitung_rata_rata()
        return total / len(self.__data)