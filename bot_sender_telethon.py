import csv
import time
import random
import datetime
import asyncio
from telethon import TelegramClient

# ==============================================================================
# 1. DATA PRIBADI (SUDAH DIISI)
# ==============================================================================
API_ID = 32048674
API_HASH = 'bf37a1be0bda056a021d880ac119278a'
BOT_USERNAME = '@LBskripsi_bot'
SESSION_NAME = 'sesi_pengujian_hilwan'

# ==============================================================================
# 2. KONFIGURASI SKENARIO (PILIH SALAH SATU)
# ==============================================================================
# Ubah angka di bawah ini untuk memilih skenario:
# 1 = LOW    (Burst 2 pesan)  -> Total 20 Pesan
# 2 = MEDIUM (Burst 3 pesan)  -> Total 30 Pesan
# 3 = HIGH   (Burst 4 pesan)  -> Total 28 Pesan (Batas Aman Maksimal)

PILIHAN_SKENARIO = 3  # <--- GANTI ANGKA INI (1, 2, atau 3)

# Logic Penentuan Jumlah Burst & Putaran
if PILIHAN_SKENARIO == 1:
    NAMA_SKENARIO = "LOW TRAFFIC"
    BURST_SIZE = 2       # Kirim 2 pesan sekaligus
    JUMLAH_PUTARAN = 10  # 10 kali putaran
elif PILIHAN_SKENARIO == 2:
    NAMA_SKENARIO = "MEDIUM TRAFFIC"
    BURST_SIZE = 3       # Kirim 3 pesan sekaligus
    JUMLAH_PUTARAN = 10  # 10 kali putaran
elif PILIHAN_SKENARIO == 3:
    NAMA_SKENARIO = "HIGH TRAFFIC (SPIKE)"
    BURST_SIZE = 4       # Kirim 4 pesan sekaligus
    JUMLAH_PUTARAN = 7   # 7 kali saja biar aman (Total 28 pesan)
else:
    print("Pilihan Salah! Default ke Low.")
    NAMA_SKENARIO = "DEFAULT LOW"
    BURST_SIZE = 2
    JUMLAH_PUTARAN = 5

# ==============================================================================
# 3. DAFTAR PESAN (VARIASI BEBAN)
# ==============================================================================
DAFTAR_PESAN = [
    # Ringan
    "Halo", "Tes Pagi", "Apa kabar?", "Cek koneksi",
    # Sedang (Teori)
    "Jelaskan apa itu Load Balancing", 
    "Apa fungsi utama Nginx?",
    "Apa bedanya Docker dan VM?",
    "Sebutkan 3 algoritma balancing",
    "Apa itu Round Robin?",
    # Berat (Analisis/Kreatif)
    "Buatkan puisi pendek tentang teknologi AI",
    "Jelaskan sejarah komputer secara singkat",
    "Berikan 5 tips keamanan server linux",
    "Buatkan contoh kode Python Hello World",
    "Jelaskan perbedaan TCP dan UDP detail"
]

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

# ==============================================================================
# FUNGSI PENGIRIM PESAN (WORKER)
# ==============================================================================
async def kirim_satu_pesan(urutan_batch, index_pesan, pesan):
    """
    Fungsi ini berjalan paralel. Mengirim pesan dan mencatat waktunya sendiri.
    FIX: Menambahkan exclusive=False agar bisa multi-chat bersamaan.
    """
    waktu_kirim_str = datetime.datetime.now().strftime('%H:%M:%S')
    
    # --- PERBAIKAN DI SINI ---
    # Tambahkan parameter 'exclusive=False' agar tidak error saat burst
    async with client.conversation(BOT_USERNAME, timeout=60, exclusive=False) as conv:
        start_time = time.time()
        
        try:
            # Kirim pesan
            await conv.send_message(pesan)
            
            # Tunggu balasan
            response = await conv.get_response()
            
            end_time = time.time()
            duration_ms = (end_time - start_time) * 1000
            
            # Buat laporan singkat di layar
            print(f"   [Pesan {index_pesan}] Balasan diterima: {duration_ms:.2f} ms")
            
            return {
                "batch": urutan_batch,
                "msg_index": index_pesan,
                "waktu": waktu_kirim_str,
                "pesan": pesan,
                "durasi": duration_ms,
                "status": "Sukses"
            }
            
        except Exception as e:
            print(f"   [Pesan {index_pesan}] ❌ Gagal/Timeout: {e}")
            return {
                "batch": urutan_batch,
                "msg_index": index_pesan,
                "waktu": waktu_kirim_str,
                "pesan": pesan,
                "durasi": 0,
                "status": f"Error: {str(e)}"
            }

# ==============================================================================
# PROGRAM UTAMA
# ==============================================================================
async def main():
    await client.start()
    
    # Nama file otomatis ada timestamp biar gak ketimpa
    timestamp = int(time.time())
    nama_file = f"hasil_{NAMA_SKENARIO.split()[0].lower()}_{timestamp}.csv"
    
    print("\n" + "="*60)
    print(f"   MULAI PENGUJIAN SKRIPSI: {NAMA_SKENARIO}")
    print(f"   Target Bot : {BOT_USERNAME}")
    print(f"   Skenario   : {BURST_SIZE} Pesan/Batch (Burst)")
    print(f"   Total Data : {JUMLAH_PUTARAN * BURST_SIZE} Request")
    print(f"   Simpan ke  : {nama_file}")
    print("="*60 + "\n")
    
    # Buka file CSV
    with open(nama_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Header Kolom Excel
        writer.writerow(['Batch_ID', 'No_Urut_Burst', 'Waktu_Kirim', 'Pesan', 'Response_Time_ms', 'Status'])
        
        for batch in range(1, JUMLAH_PUTARAN + 1):
            print(f"🚀 Batch {batch}/{JUMLAH_PUTARAN} : Mengirim {BURST_SIZE} pesan bersamaan...")
            
            # 1. Siapkan Paket Pesan (Tasks)
            tasks = []
            for i in range(1, BURST_SIZE + 1):
                pesan_acak = random.choice(DAFTAR_PESAN)
                # Masukkan ke antrian eksekusi
                tasks.append(kirim_satu_pesan(batch, i, pesan_acak))
                
                # Jeda mikro (0.1 detik) sangat penting agar urutan masuk server rapi
                await asyncio.sleep(0.1) 

            # 2. TEMBAK SEMUA BERSAMAAN (Async Gather)
            hasil_batch = await asyncio.gather(*tasks)
            
            # 3. Simpan Hasil ke CSV
            for hasil in hasil_batch:
                writer.writerow([
                    hasil['batch'], 
                    hasil['msg_index'], 
                    hasil['waktu'], 
                    hasil['pesan'], 
                    f"{hasil['durasi']:.2f}", 
                    hasil['status']
                ])
            
            # 4. ISTIRAHAT (COOLING DOWN) - WAJIB AGAR TIDAK DIBLOKIR
            if batch < JUMLAH_PUTARAN:
                # Random 15 sampai 20 detik
                waktu_istirahat = random.uniform(15, 20)
                print(f"☕ Selesai Batch {batch}. Istirahat aman {waktu_istirahat:.1f} detik...\n")
                await asyncio.sleep(waktu_istirahat)

    print("\n" + "="*60)
    print("🏁 PENGUJIAN SELESAI!")
    print(f"📂 Silakan buka file: {nama_file}")
    print("="*60)

if __name__ == '__main__':
    with client:
        client.loop.run_until_complete(main())