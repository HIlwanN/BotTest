# Panduan Upload ke GitHub

## 📋 Persiapan

1. **Pastikan Git sudah terinstall:**
   ```bash
   git --version
   ```

2. **Pastikan file sensitif sudah di-ignore:**
   - File `.session` (session Telethon)
   - File `.env` (jika ada)
   - File CSV/data hasil testing
   - Semua sudah tercakup di `.gitignore`

## 🚀 Langkah-langkah Upload

### 1. Inisialisasi Git Repository

```bash
# Inisialisasi repository
git init

# Tambahkan semua file (file sensitif otomatis di-ignore oleh .gitignore)
git add .

# Commit pertama
git commit -m "Initial commit: Bot Telegram Auto Sender"
```

### 2. Buat Repository di GitHub

1. Buka https://github.com
2. Klik tombol **"+"** di pojok kanan atas → **"New repository"**
3. Isi:
   - **Repository name**: `telegram-bot-sender` (atau nama lain)
   - **Description**: "Bot Telegram untuk mengirim pesan otomatis ke bot lain"
   - **Visibility**: Pilih **Public** atau **Private**
   - **JANGAN** centang "Initialize with README" (karena sudah ada)
4. Klik **"Create repository"**

### 3. Hubungkan Local Repository ke GitHub

```bash
# Tambahkan remote repository (ganti YOUR_USERNAME dan REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Atau jika menggunakan SSH:
# git remote add origin git@github.com:YOUR_USERNAME/REPO_NAME.git

# Verifikasi remote
git remote -v
```

### 4. Push ke GitHub

```bash
# Push ke branch main/master
git branch -M main
git push -u origin main
```

Jika menggunakan branch `master`:
```bash
git branch -M master
git push -u origin master
```

## ✅ Verifikasi

1. Buka repository di GitHub
2. Pastikan semua file sudah ter-upload
3. **PENTING:** Pastikan file sensitif TIDAK ter-upload:
   - ❌ File `.session` tidak ada
   - ❌ File `.env` tidak ada
   - ❌ File CSV tidak ada

## 🔒 Keamanan

### File yang TIDAK BOLEH di-upload:

- ✅ **File `.session`** - Berisi autentikasi Telegram (SUDAH di-ignore)
- ✅ **File `.env`** - Berisi API keys/tokens (SUDAH di-ignore)
- ✅ **File CSV** - Data hasil testing (SUDAH di-ignore)

### Jika Terlanjur Upload File Sensitif:

1. **Hapus file dari repository:**
   ```bash
   git rm --cached *.session
   git rm --cached .env
   git commit -m "Remove sensitive files"
   git push
   ```

2. **Ubah credentials yang sudah ter-upload:**
   - Generate API keys baru
   - Buat session baru
   - Update `.env` dengan credentials baru

## 📝 Update Repository

Setelah perubahan, update repository:

```bash
# Tambahkan perubahan
git add .

# Commit dengan pesan deskriptif
git commit -m "Update: deskripsi perubahan"

# Push ke GitHub
git push
```

## 🌟 Tips

1. **Gunakan commit message yang jelas:**
   ```bash
   git commit -m "Add: fitur keamanan rate limiting"
   git commit -m "Fix: error handling untuk FloodWait"
   ```

2. **Buat branch untuk fitur baru:**
   ```bash
   git checkout -b feature/nama-fitur
   # ... buat perubahan ...
   git commit -m "Add: nama fitur"
   git push -u origin feature/nama-fitur
   ```

3. **Tambahkan tags untuk versi:**
   ```bash
   git tag -a v1.0.0 -m "Release version 1.0.0"
   git push origin v1.0.0
   ```

## 📚 Referensi

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Git Ignore Patterns](https://git-scm.com/docs/gitignore)

---

**Selamat! Repository Anda sudah ter-upload ke GitHub! 🎉**

