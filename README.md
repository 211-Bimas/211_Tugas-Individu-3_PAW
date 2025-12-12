# Tugas 3 Pemrograman Web RA - Membuat Analisi Review Produk

## Deskripsi
Aplikasi untuk menganalisis review produk secara otomatis menggunakan AI. Dengan cara menentukan sentimen (Positif/Negatif) dan mengekstrak poin-poin penting dari ulasan pengguna.

---

## Fitur - Fitur
* **Input Review:** Pengguna dapat memasukkan nama produk dan teks ulasan.
* **Sentiment Analysis:** Menggunakan **Hugging Face** untuk menentukan apakah ulasan bersifat Positif atau Negatif.
* **Key Point Extraction:** Menggunakan **Gemini AI** untuk merangkum poin-poin utama dari ulasan.
* **Database Storage:** Menyimpan hasil analisis ke database **PostgreSQL**.
* **History Display:** Menampilkan riwayat ulasan yang pernah dianalisis.

---

## Alat dan Bahan
**Backend:**
* Python
* Pyramid Framework
* SQLAlchemy (ORM)
* PostgreSQL (Database)
* Gemini AI API
* Hugging Face API

**Frontend:**
* ReactJS
* CSS

---

## Cara Menjalankan
**Menjalankan Backend**
- cd ke folder backendnya
- aktifkan virtual environtment di folder backend: venv\Scripts\activate
- jalankan di folder backend: python app.py

**Menjalankan Frontend**
- cd ke folder backend dulu
- aktifkan virtual environtment di folder backend: venv\Scripts\activate
- pindah ke folder frontend: cd ..\frontend\
- jalankan di folder frontend: npm run dev

Note: Jalankan keduanya simultaneously! Jadi menggunakan 2 terminal untuk masing2.

---

## Hasil 
**Tampilan:**
<img width="1919" height="922" alt="Tampilan Depan" src="https://github.com/user-attachments/assets/6a82c4f7-8420-4468-90a2-dcd2e89b7198" />


**Database:**
<img width="1478" height="268" alt="Database" src="https://github.com/user-attachments/assets/818509b0-4887-43a4-8444-dfe8802fa462" />

