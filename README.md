# Bot Telegram Auto Sender

Bot Telegram untuk mengirim pesan otomatis ke bot lain (@LBskripsi_bot).

## Fitur

- ✅ Mengirim pesan tunggal ke bot target
- ✅ Mengirim beberapa pesan sekaligus dengan delay
- ✅ Interface interaktif yang mudah digunakan
- ✅ Error handling yang baik

## Instalasi

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Dapatkan Bot Token dari BotFather:**
   - Buka Telegram dan cari [@BotFather](https://t.me/BotFather)
   - Kirim command `/newbot`
   - Ikuti instruksi untuk membuat bot baru
   - Salin token yang diberikan

## Penggunaan

### Cara 1: Menggunakan Environment Variable (Recommended)

**Windows (PowerShell):**
```powershell
$env:TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN_HERE"
python bot_sender.py
```

**Windows (CMD):**
```cmd
set TELEGRAM_BOT_TOKEN=YOUR_BOT_TOKEN_HERE
python bot_sender.py
```

**Linux/Mac:**
```bash
export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN_HERE"
python bot_sender.py
```

### Cara 2: Input Manual

Jalankan script dan masukkan token saat diminta:
```bash
python bot_sender.py
```

## Cara Kerja

1. Jalankan script `bot_sender.py`
2. Bot akan **otomatis menginisialisasi chat** dengan bot target saat pertama kali mengirim pesan
3. Pilih opsi:
   - **Opsi 1**: Kirim pesan tunggal
   - **Opsi 2**: Kirim beberapa pesan dengan delay
   - **Opsi 3**: Cek koneksi dengan bot target (akan otomatis inisialisasi jika perlu)
   - **Opsi 4**: Keluar
4. Masukkan pesan yang ingin dikirim
5. Pesan akan otomatis dikirim ke @LBskripsi_bot

**Catatan:** Bot AI tidak memerlukan `/start`, tapi Telegram perlu inisialisasi chat untuk bot-to-bot communication. Bot ini akan menangani inisialisasi secara otomatis.

## Catatan Penting

⚠️ **Penting:**
- Bot target (@LBskripsi_bot) adalah bot AI yang sudah aktif otomatis dan **tidak memerlukan `/start`**
- Namun, Telegram memerlukan inisialisasi chat terlebih dahulu untuk bot-to-bot communication
- Bot ini akan **otomatis menginisialisasi chat** saat pertama kali mengirim pesan
- Beberapa bot mungkin memiliki rate limiting, jadi gunakan delay yang wajar
- Pastikan bot Anda memiliki izin untuk mengirim pesan ke bot lain

## Solusi Alternatif: Menggunakan Telethon (RECOMMENDED)

⚠️ **Jika mengalami error "Chat not found" terus-menerus**, gunakan solusi alternatif dengan Telethon:

Telegram memiliki **batasan untuk bot-to-bot communication**. Solusi terbaik adalah menggunakan **user account** (bukan bot account) dengan Telethon.

🔒 **PENTING:** Bot ini menggunakan user account. **Baca [SECURITY.md](SECURITY.md)** untuk panduan keamanan lengkap agar akun tidak terbanned!

### Cara Menggunakan Telethon:

1. **Dapatkan API Credentials:**
   - Buka https://my.telegram.org/apps
   - Login dengan nomor telepon Telegram Anda
   - Salin **API ID** dan **API Hash**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan script Telethon:**
   ```bash
   python bot_sender_telethon.py
   ```

4. **Masukkan credentials saat diminta:**
   - API ID
   - API Hash
   - Nomor telepon (dengan kode negara, contoh: +6281234567890)
   - Kode verifikasi yang dikirim ke Telegram

**Keuntungan menggunakan Telethon:**
- ✅ Lebih reliable untuk mengirim pesan ke bot
- ✅ Tidak ada masalah "Chat not found"
- ✅ Menggunakan akun Telegram biasa (bukan bot)
- ✅ Bisa mengirim pesan langsung tanpa inisialisasi
- ✅ **Fitur keamanan lengkap** untuk mencegah ban:
  - Rate limiting (maksimal 20 pesan/menit)
  - Auto-delay dengan random jitter (2-5 detik)
  - Auto-wait untuk FloodWaitError
  - Delay ekstra setiap 10 pesan

## Troubleshooting

**Error: "Chat not found"** ⚠️ **PALING UMUM**

Ini terjadi karena Telegram memiliki **batasan untuk bot-to-bot communication**. Bot tidak bisa langsung mengirim pesan ke bot lain tanpa chat yang sudah terinisialisasi sebelumnya.

**Solusi:**
1. **Gunakan `bot_sender_telethon.py`** (RECOMMENDED) - Menggunakan user account, lebih reliable
2. Atau **kirim pesan pertama secara manual** ke [@LBskripsi_bot](https://t.me/LBskripsi_bot) di Telegram menggunakan akun Anda sendiri
3. Setelah chat terinisialisasi, baru gunakan `bot_sender.py`

**Catatan:** Bot AI sudah aktif otomatis, tapi Telegram memerlukan inisialisasi chat untuk bot-to-bot communication. Menggunakan user account (Telethon) menghindari masalah ini.

**Error: "Unauthorized"**
- Pastikan token bot Anda valid
- Cek apakah bot sudah diaktifkan di BotFather

**Error: "Rate limit exceeded"**
- Kurangi frekuensi pengiriman pesan
- Tambahkan delay yang lebih lama antar pesan

## 📤 Upload ke GitHub

Ingin mengupload project ini ke GitHub? Ikuti panduan lengkap di [GITHUB_SETUP.md](GITHUB_SETUP.md)

**Quick Start:**
```bash
# Windows PowerShell
.\setup_github.ps1

# Atau manual
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main
```

**⚠️ PENTING:** Pastikan file sensitif (`.session`, `.env`, `.csv`) tidak ter-upload! File `.gitignore` sudah dikonfigurasi untuk melindungi file-file tersebut.

## Lisensi

MIT License

