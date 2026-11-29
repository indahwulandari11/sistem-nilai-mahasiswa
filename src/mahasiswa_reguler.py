from src.mahasiswa import Mahasiswa


class MahasiswaReguler(Mahasiswa):
    """Mahasiswa reguler: lulus jika rata-rata >= 60."""

    BATAS_LULUS = 60

    def __init__(self, nama, nim):
        super().__init__(nama, nim)

    def tentukan_status(self):
        if self.hitung_rata_rata() >= self.BATAS_LULUS:
            return "Lulus"
        return "Tidak Lulus"

    def get_jenis(self):
        return "Reguler"