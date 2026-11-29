from src.mahasiswa_reguler import MahasiswaReguler
from src.mahasiswa_beasiswa import MahasiswaBeasiswa
from src.daftar_mahasiswa import DaftarMahasiswa


def tampilkan(mhs):
    print(f"NIM     : {mhs.get_nim()}")
    print(f"Nama    : {mhs.get_nama()}")
    print(f"Jenis   : {mhs.get_jenis()}")
    print(f"Nilai   : {mhs.get_nilai()}")
    print(f"Rata2   : {mhs.hitung_rata_rata():.2f}")
    print(f"Grade   : {mhs.tentukan_grade()}")
    print(f"Status  : {mhs.tentukan_status()}")
    print("-" * 30)


def menu():
    print("\n=== SISTEM NILAI MAHASISWA ===")
    print("1. Tambah mahasiswa")
    print("2. Tambah nilai")
    print("3. Cari mahasiswa")
    print("4. Tampilkan semua")
    print("5. Hapus mahasiswa")
    print("0. Keluar")


def main():
    daftar = DaftarMahasiswa()

    while True:
        menu()
        pilihan = input("Pilih menu: ").strip()

        try:
            if pilihan == "1":
                nama = input("Nama: ").strip()
                nim = input("NIM: ").strip()
                if nama == "" or nim == "":
                    raise ValueError("Nama dan NIM tidak boleh kosong")
                jenis = input("Jenis (1=Reguler, 2=Beasiswa): ").strip()
                if jenis == "1":
                    daftar.tambah(MahasiswaReguler(nama, nim))
                elif jenis == "2":
                    beasiswa = input("Nama beasiswa: ").strip()
                    daftar.tambah(MahasiswaBeasiswa(nama, nim, beasiswa))
                else:
                    raise ValueError("Jenis harus 1 atau 2")
                print("Mahasiswa berhasil ditambahkan.")

            elif pilihan == "2":
                nim = input("NIM: ").strip()
                mhs = daftar.cari(nim)
                nilai = float(input("Nilai (0-100): "))
                mhs.tambah_nilai(nilai)
                print("Nilai berhasil ditambahkan.")

            elif pilihan == "3":
                nim = input("NIM: ").strip()
                tampilkan(daftar.cari(nim))

            elif pilihan == "4":
                if len(daftar.semua()) == 0:
                    print("Belum ada data.")
                for mhs in daftar.semua():
                    tampilkan(mhs)
                print(f"Rata-rata kelas: {daftar.rata_rata_kelas():.2f}")

            elif pilihan == "5":
                nim = input("NIM: ").strip()
                daftar.hapus(nim)
                print("Mahasiswa berhasil dihapus.")

            elif pilihan == "0":
                print("Terima kasih.")
                break

            else:
                print("Pilihan tidak valid.")

        except ValueError as e:
            print(f"Input salah: {e}")
        except LookupError as e:
            print(f"Data tidak ditemukan: {e}")


if __name__ == "__main__":
    main()