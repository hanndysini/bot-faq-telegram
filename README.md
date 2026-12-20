# Bot FAQ Telegram

Bot Telegram sederhana untuk menjawab pertanyaan pelanggan yang sering ditanyakan, seperti jam buka, alamat, dan menu. Pertanyaan yang belum punya jawaban dicatat ke file CSV.

Contoh pada repository ini memakai data toko kopi fiktif. Data bisa diganti dengan usaha lain tanpa mengubah kode utama.

## Cara kerja

- Bot mencocokkan kata kunci dari pesan pengguna dengan daftar di `faq.py`.
- Kalau ada yang cocok, bot membalas jawabannya.
- Kalau tidak ada, bot membalas pesan default dan mencatat pertanyaannya ke `log_pertanyaan.csv`.

## Menjalankan

1. Buat bot baru lewat @BotFather dan salin tokennya.
2. Install library: `pip install -r requirements.txt`
3. Buat file `.env` berisi: `TELEGRAM_TOKEN=token_dari_botfather`
4. Jalankan: `python main.py`

## Mengganti data

Ubah isi `FAQ` di `faq.py`. Setiap pasangan berisi kata kunci dan jawaban.

## Catatan

Token jangan pernah diunggah ke repository. File `.env` sudah masuk `.gitignore`.

## Demo

Lihat video demo di [LinkedIn](https://lnkd.in/p/g8VHTuc3).
