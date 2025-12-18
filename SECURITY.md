# Panduan Keamanan - Mencegah Ban Telegram

## ⚠️ PENTING: Baca Sebelum Menggunakan!

Bot ini menggunakan akun Telegram **user account** (bukan bot account). Penggunaan yang tidak bijak dapat menyebabkan akun Anda **dibanned oleh Telegram**.

## 🔒 Fitur Keamanan yang Sudah Diterapkan

### 1. Rate Limiting
- **Maksimal 20 pesan per menit** (sangat aman)
- Otomatis reset setiap menit
- Peringatan jika mendekati limit

### 2. Auto-Delay dengan Jitter
- **Minimum delay: 2 detik** antar pesan
- **Random jitter: 0-3 detik** untuk menghindari pattern
- Delay total: 2-5 detik (random)

### 3. Auto-Wait untuk FloodWaitError
- Otomatis menunggu jika Telegram memberikan FloodWait
- Menampilkan countdown
- Otomatis retry setelah menunggu

### 4. Delay Ekstra Setiap Batch
- Delay **10 detik** setiap 10 pesan
- Memberikan waktu istirahat untuk akun

### 5. Tracking dan Monitoring
- Menampilkan rate limit status
- Timestamp untuk setiap pesan
- Counter pesan per menit

## 📋 Best Practices

### ✅ DO (Lakukan):
1. **Gunakan delay yang wajar** (minimum 2 detik)
2. **Jangan mengirim terlalu banyak pesan sekaligus** (maksimal 20 per menit)
3. **Berikan jeda** jika mengirim banyak pesan
4. **Monitor rate limit** yang ditampilkan
5. **Ikuti FloodWait** jika muncul
6. **Gunakan akun yang sudah lama** (lebih aman dari akun baru)

### ❌ DON'T (Jangan Lakukan):
1. **Jangan mengirim pesan terlalu cepat** (< 2 detik)
2. **Jangan mengirim ratusan pesan sekaligus** tanpa jeda
3. **Jangan mengabaikan FloodWaitError**
4. **Jangan menggunakan delay 0 atau sangat kecil**
5. **Jangan spam** - gunakan dengan bijak!

## ⚙️ Konfigurasi Keamanan

Anda dapat mengubah konfigurasi di `bot_sender_telethon.py`:

```python
self.MIN_DELAY = 2.0  # Minimum delay (detik)
self.MAX_DELAY_JITTER = 3.0  # Random jitter maksimal (detik)
self.MIN_DELAY_BETWEEN_BATCHES = 10.0  # Delay antar batch (detik)
self.MAX_MESSAGES_PER_MINUTE = 20  # Maksimal pesan per menit
```

**⚠️ Peringatan:** Mengurangi nilai-nilai ini dapat meningkatkan risiko ban!

## 🚨 Tanda-tanda Risiko Ban

Jika Anda melihat:
- FloodWaitError yang sering muncul
- FloodWait dengan waktu yang sangat lama (> 1 jam)
- Error "Too many requests"
- Akun tiba-tiba tidak bisa mengirim pesan

**SEGERA BERHENTI** dan tunggu beberapa jam sebelum mencoba lagi!

## 📊 Contoh Penggunaan Aman

### ✅ AMAN:
```
- 10 pesan dengan delay 3 detik = ~30 detik
- Jeda 1 menit
- 10 pesan lagi dengan delay 3 detik
- Total: 20 pesan dalam ~2 menit
```

### ❌ TIDAK AMAN:
```
- 100 pesan dengan delay 0.5 detik = ~50 detik
- Tidak ada jeda
- Total: 100 pesan dalam 1 menit
```

## 🔍 Monitoring

Bot akan menampilkan:
- Rate limit status: `Rate: X/20 pesan per menit`
- Timestamp untuk setiap pesan
- Peringatan jika mendekati limit

**Selalu perhatikan** informasi ini saat menggunakan bot!

## 💡 Tips Tambahan

1. **Gunakan pada waktu yang berbeda** - jangan mengirim semua pesan dalam satu waktu
2. **Variasi pesan** - hindari mengirim pesan yang sama berulang-ulang
3. **Test dulu** - coba dengan sedikit pesan sebelum mengirim banyak
4. **Backup akun** - pastikan Anda punya akses ke email/nomor telepon untuk recovery

## ⚖️ Disclaimer

Penggunaan bot ini adalah **tanggung jawab Anda sendiri**. Penulis tidak bertanggung jawab jika akun Anda dibanned oleh Telegram. Gunakan dengan bijak dan ikuti best practices di atas.

## 📞 Jika Terkena Ban

Jika akun Anda terkena ban:
1. **Jangan panik** - ban biasanya bersifat sementara
2. **Tunggu beberapa jam/hari** sebelum mencoba lagi
3. **Kurangi frekuensi** pengiriman pesan
4. **Gunakan delay yang lebih lama**
5. **Hubungi support Telegram** jika ban permanen

---

**Ingat:** Lebih baik lambat tapi aman daripada cepat tapi banned! 🛡️


