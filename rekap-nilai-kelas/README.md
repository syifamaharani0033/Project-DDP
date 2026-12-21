# Aplikasi Rekap Nilai Kelas

Proyek akhir mata kuliah Dasar-Dasar Pemrograman (DDP), Kelompok 20.

## Deskripsi
Aplikasi web sederhana untuk memasukkan nilai mahasiswa, menghitung nilai akhir, menentukan grade dan status, lalu menampilkan rekap, statistik, peringkat, dan pencarian.

Aplikasi online: https://project-uas-ddp-tugas-akhir-qzeemmjyz7geumulruzxc2.streamlit.app

## Tujuan
- Membantu merekap nilai kelas dengan perhitungan otomatis.
- Menerapkan konsep DDP: fungsi, percabangan, perulangan, list, dictionary, class, dan rekursi.

## Fitur
1. Input nama serta nilai Tugas, UTS, dan UAS (0-100).
2. Validasi input, termasuk penolakan nama yang sudah terdaftar.
3. Nilai akhir = 30% Tugas + 30% UTS + 40% UAS.
4. Grade: A (>=85), B (>=75), C (>=65), D (>=50), E (<50).
5. Status: Lulus (>=65) atau Remedial.
6. Tabel rekap yang terurut berdasarkan nilai akhir.
7. Statistik kelas dan grafik jumlah grade.
8. Peringkat dengan algoritma Merge Sort rekursif.
9. Pencarian berdasarkan nama atau grade.

## Teknologi
- Python
- Streamlit 1.68.0

## Struktur Folder
```
rekap-nilai-kelas/
  app.py            # antarmuka Streamlit
  logika.py         # validasi, perhitungan, class, Merge Sort, pencarian
  teslogika.py      # pengujian logika
  requirements.txt  # dependensi
  README.md         # dokumentasi
```

## Cara Penggunaan
1. Isi nama dan ketiga nilai, lalu klik **Simpan Data Mahasiswa**.
2. Lihat nilai akhir, grade, dan status mahasiswa terakhir.
3. Gulir ke bawah untuk melihat rekap, statistik, dan peringkat.
4. Ketik nama atau grade pada kolom pencarian, lalu tekan Enter.

## Keterbatasan
- Data hanya disimpan selama sesi berjalan (`st.session_state`), tidak memakai database.
- Pencarian dengan huruf grade (misalnya "A") juga menampilkan nama yang mengandung huruf tersebut.
- Kata kunci berisi spasi saja menampilkan semua data.
- Nilai desimal pada form dibulatkan menjadi bilangan bulat tanpa pemberitahuan.

## Penggunaan Asisten AI
**AI yang Digunakan:**
1. **Syifa:** memakai ChatGPT (OpenAI)
   Digunakan sebagai alat bantu dalam proses pengembangan aplikasi Rekap Nilai Kelas, meliputi:
   - Membantu penyusunan algoritma, flowchart, dan pseudocode.
   - Membantu memahami fungsi serta logika kode Python.
   - Membantu proses debugging dan identifikasi kesalahan program.
2. **Yuga:** memakai  ChatGPT (OpenAI)
Digunakan sebagai alat bantu dalam proses pengembangan antarmuka dan deployment aplikasi Rekap Nilai Kelas, meliputi:
   - Membantu menyusun dan mengembangkan kode program pada file app.py.
   - Membantu merancang tampilan antarmuka aplikasi agar mudah digunakan.
   - Membantu proses debugging dan memperbaiki kesalahan pada kode program.
   - Membantu proses penggunaan GitHub sebagai repositori proyek.
   - Membantu memahami dan menyelesaikan kendala dalam proses deployment aplikasi ke Streamlit Cloud.
2. **Akmal:** memakai Claude (Anthropic) untuk memahami kode, menyusun skenario dan dokumentasi pengujian, menyusun README dan slide, serta membantu langkah Git.

## 🎥 Video Demonstrasi Project
Berikut merupakan video demonstrasi penggunaan aplikasi.
[▶️ Tonton Video Demonstrasi](https://github.com/syifamaharani0033/Project-DDP/blob/main/ujicobaapp.mp4)
