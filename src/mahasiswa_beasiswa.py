from src.mahasiswa import Mahasiswa


class MahasiswaBeasiswa(Mahasiswa):
    """Mahasiswa beasiswa: lulus jika rata-rata >= 75."""

    BATAS_LULUS = 75

    def __init__(self, nama, nim, nama_beasiswa):
        super().__init__(nama, nim)
        self.__nama_beasiswa = nama_beasiswa

    def get_nama_beasiswa(self):
        return self.__nama_beasiswa

    def tentukan_status(self):
        if self.hitung_rata_rata() >= self.BATAS_LULUS:
            return "Lulus"
        return "Tidak Lulus (syarat beasiswa belum terpenuhi)"

    def get_jenis(self):
        return "Beasiswa"