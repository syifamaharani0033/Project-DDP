
# ==========================================
# APLIKASI REKAP NILAI KELAS
# Modul: logika.py
# ==========================================


# FUNGSI VALIDASI INPUT
def validasi_input(nama, nilai, bobot):

    if not isinstance(nama, str) or not nama.strip():
        return False, "Nama mahasiswa harus diisi."

    if not isinstance(nilai, dict) or not isinstance(bobot, dict):
        return False, "Nilai dan bobot harus berbentuk dictionary."

    if not nilai or set(nilai.keys()) != set(bobot.keys()):
        return False, "Komponen nilai dan bobot harus sama."

    for komponen, angka in nilai.items():
        if not isinstance(angka, (int, float)) or isinstance(angka, bool):
            return False, f"Nilai {komponen} harus berupa angka."

        if not 0 <= angka <= 100:
            return False, f"Nilai {komponen} harus berada pada rentang 0-100."

    for komponen, angka in bobot.items():
        if not isinstance(angka, (int, float)) or isinstance(angka, bool):
            return False, f"Bobot {komponen} harus berupa angka."

        if angka < 0:
            return False, f"Bobot {komponen} tidak boleh negatif."

    if abs(sum(bobot.values()) - 100) > 1e-9:
        return False, "Total bobot harus tepat 100%."

    return True, "Data valid."


# FUNGSI KONVERSI GRADE
def konversi_grade(nilai_akhir):

    if not isinstance(nilai_akhir, (int, float)) or isinstance(nilai_akhir, bool):
        raise TypeError("Nilai akhir harus berupa angka.")

    if not 0 <= nilai_akhir <= 100:
        raise ValueError("Nilai akhir harus berada pada rentang 0-100.")

    if nilai_akhir >= 85:
        return "A"
    elif nilai_akhir >= 75:
        return "B"
    elif nilai_akhir >= 65:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


# FUNGSI PENENTUAN STATUS
def tentukan_status(nilai_akhir):

    if not isinstance(nilai_akhir, (int, float)) or isinstance(nilai_akhir, bool):
        raise TypeError("Nilai akhir harus berupa angka.")

    if not 0 <= nilai_akhir <= 100:
        raise ValueError("Nilai akhir harus berada pada rentang 0-100.")

    if nilai_akhir >= 65:
        return "Lulus"

    return "Remedial"


# FUNGSI CLASS MAHASISWA
class Mahasiswa:

    def _init_(self, nama, nilai, bobot):
        self.nama = nama
        self.nilai = nilai
        self.bobot = bobot
        self.nilai_akhir = 0
        self.grade = ""
        self.status = ""
        self.peringkat = 0

    # Menghitung nilai akhir berbobot
    def hitung_nilai_akhir(self):

        total = 0

        for komponen in self.nilai:
            total += self.nilai[komponen] * self.bobot[komponen]

        self.nilai_akhir = round(total / 100, 2)

        return self.nilai_akhir

    # Menentukan grade
    def tentukan_grade(self):

        self.grade = konversi_grade(self.nilai_akhir)

        return self.grade

    # Menentukan status kelulusan
    def tentukan_status(self):

        self.status = tentukan_status(self.nilai_akhir)

        return self.status

    # Memproses seluruh nilai mahasiswa
    def proses_nilai(self):

        self.hitung_nilai_akhir()
        self.tentukan_grade()
        self.tentukan_status()


# FUNGSI MENAMBAHKAN MAHASISWA
def tambah_mahasiswa(data_mahasiswa, nama, nilai, bobot):

    valid, pesan = validasi_input(nama, nilai, bobot)

    if not valid:
        return False, pesan

    # Membuat objek mahasiswa
    mahasiswa = Mahasiswa(nama.strip(), nilai.copy(), bobot.copy())

    # Mengolah nilai mahasiswa
    mahasiswa.proses_nilai()

    # Menyimpan objek ke dalam list
    data_mahasiswa.append(mahasiswa)

    return True, "Data mahasiswa berhasil ditambahkan."