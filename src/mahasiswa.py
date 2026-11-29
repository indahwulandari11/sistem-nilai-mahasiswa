class Mahasiswa:
    """Class dasar yang menyimpan data seorang mahasiswa."""

    def __init__(self, nama, nim):
        self.__nama = nama      # atribut private (encapsulation)
        self.__nim = nim
        self.__nilai = []       # list untuk menyimpan nilai

    # Getter
    def get_nama(self):
        return self.__nama

    def get_nim(self):
        return self.__nim

    def get_nilai(self):
        return self.__nilai

    # Setter dengan validasi
    def set_nama(self, nama):
        if nama.strip() == "":
            raise ValueError("Nama tidak boleh kosong")
        self.__nama = nama

    def tambah_nilai(self, nilai):
        if nilai < 0 or nilai > 100:
            raise ValueError("Nilai harus antara 0 dan 100")
        self.__nilai.append(nilai)

    def hitung_rata_rata(self):
        if len(self.__nilai) == 0:
            return 0
        total = 0
        for n in self.__nilai:      # perulangan
            total += n
        return total / len(self.__nilai)

    def tentukan_grade(self):
        rata = self.hitung_rata_rata()
        if rata >= 85:              # percabangan
            return "A"
        elif rata >= 70:
            return "B"
        elif rata >= 60:
            return "C"
        elif rata >= 50:
            return "D"
        else:
            return "E"