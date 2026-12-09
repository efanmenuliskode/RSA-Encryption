# RSA-Encryption
Zefanya Zachary Soelistiono - 5052251032, M. Khoiruz Zadit Taqwa - 5052251003, Grandys Aldizar Santoso - 5052251027
# 🔐 Dashboard Kriptografi RSA (Streamlit)

Aplikasi web interaktif berbasis **Python** dan **Streamlit** untuk mendemonstrasikan algoritma kriptografi asimetris **RSA (Rivest–Shamir–Adleman)** — mulai dari pembangkitan kunci (*Key Generation*), enkripsi per karakter ASCII/Unicode, hingga dekripsi kembali menjadi pesan asli.

---

## ✨ Fitur Utama

- **Navigasi 2 Halaman (`Enkripsi` & `Dekripsi`):**
  - **Halaman Enkripsi (`app.py`):**
    - Input bilangan prima $p$, $q$, dan eksponen publik $e$.
    - Validasi otomatis bilangan prima (`sympy.isprime`), syarat $p \neq q$, $1 < e < \phi(n)$, serta $\gcd(e, \phi(n)) = 1$ (disertai saran kandidat $e$ yang valid).
    - Perhitungan otomatis Modulus ($n = p \times q$), Totient Euler ($\phi(n) = (p-1)(q-1)$), Eksponen Privat ($d \equiv e^{-1} \pmod{\phi(n)}$), **Public Key** $(e, n)$, dan **Private Key** $(d, n)$ dengan tombol salin satu klik.
    - Enkripsi pesan teks (*Plaintext*) dengan tabel rincian konversi ASCII/numerik dan perhitungan $C = M^e \bmod n$.
    - Output **Ciphertext** dalam format deretan angka dipisahkan spasi, koma, Heksadesimal, dan Base64.
  - **Halaman Dekripsi (`pages/2_Dekripsi.py`):**
    - Input **Ciphertext**, eksponen privat $d$, dan modulus $n$.
    - Perhitungan dekripsi per blok $M = C^d \bmod n$ dan konversi kembali menjadi karakter teks (*Plaintext*), lengkap dengan tabel rincian di dalam `st.expander`.
- **State Persisten Lintas Halaman:** Input angka, teks, dan hasil perhitungan tidak hilang saat berpindah antara halaman **Enkripsi** dan **Dekripsi**.
- **Desain UI/UX Modern:** Font **Noto Sans**, tata letak kartu bernuansa biru, dan switch **Light / Dark Blue Theme** di bagian atas aplikasi.
- **Penanganan Error Aman:** Menangani input kosong, $n$ terlalu kecil ($M \ge n$ atau $n \le 127$), serta format ciphertext tidak valid tanpa membuat aplikasi *crash*.

---

## 📁 Struktur Proyek

```text
.
├── .streamlit/
│   └── config.toml        # Konfigurasi tema biru default Streamlit
├── pages/
│   └── 2_Dekripsi.py      # Halaman Dekripsi RSA
├── utils/
│   ├── __init__.py
│   ├── rsa_logic.py       # Modul logika matematika RSA (validasi, keygen, enkripsi, dekripsi)
│   ├── state.py           # Helper persistensi st.session_state lintas halaman
│   └── theme.py           # Tema Light/Dark Blue, font Noto Sans, dan komponen UI
├── app.py                 # Entrypoint aplikasi & halaman Enkripsi
├── requirements.txt       # Daftar pustaka Python (streamlit, sympy)
├── .gitignore             # Pengecualian file cache/environment Git
└── README.md              # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan Secara Lokal

1. **Clone repositori ini** lalu masuk ke direktori proyek:
   ```bash
   git clone <URL-REPO-GITHUB-ANDA>
   cd <NAMA-FOLDER-REPO>
   ```

2. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
   *(Jika perintah `streamlit` tidak dikenali di `PATH`, gunakan `python -m streamlit run app.py`.)*

---

## ☁️ Deploy ke Streamlit Community Cloud

1. Upload seluruh file pada struktur di atas ke repositori GitHub Anda (tanpa folder `__pycache__`).
2. Buka [share.streamlit.io](https://share.streamlit.io/) dan login dengan akun GitHub Anda.
3. Klik **Create app** / **New app**, lalu pilih:
   - **Repository:** repositori GitHub Anda
   - **Branch:** `main` (atau branch utama Anda)
   - **Main file path:** `app.py`
4. Klik **Deploy!** — Streamlit Cloud akan otomatis membaca `requirements.txt` dan `.streamlit/config.toml`.
