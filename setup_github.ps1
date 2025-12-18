# Script PowerShell untuk Setup GitHub Repository
# Jalankan dengan: .\setup_github.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  GitHub Repository Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Cek apakah Git sudah terinstall
try {
    $gitVersion = git --version
    Write-Host "✓ Git ditemukan: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Git tidak ditemukan! Install Git terlebih dahulu." -ForegroundColor Red
    Write-Host "  Download dari: https://git-scm.com/downloads" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "Langkah 1: Inisialisasi Git Repository" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Yellow

# Cek apakah sudah ada .git
if (Test-Path .git) {
    Write-Host "⚠ Repository Git sudah ada." -ForegroundColor Yellow
    $continue = Read-Host "Lanjutkan? (y/n)"
    if ($continue -ne "y") {
        exit 0
    }
} else {
    git init
    Write-Host "✓ Repository Git diinisialisasi" -ForegroundColor Green
}

Write-Host ""
Write-Host "Langkah 2: Menambahkan File" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Yellow

# Cek file sensitif yang seharusnya di-ignore
$sensitiveFiles = @("*.session", ".env", "*.csv")
$foundSensitive = $false

foreach ($pattern in $sensitiveFiles) {
    $files = Get-ChildItem -Path . -Filter $pattern -Recurse -ErrorAction SilentlyContinue
    if ($files) {
        Write-Host "⚠ Peringatan: File sensitif ditemukan: $pattern" -ForegroundColor Yellow
        Write-Host "  Pastikan file ini ada di .gitignore!" -ForegroundColor Yellow
        $foundSensitive = $true
    }
}

if (-not $foundSensitive) {
    Write-Host "✓ Tidak ada file sensitif yang akan di-upload" -ForegroundColor Green
}

# Tambahkan semua file
git add .
Write-Host "✓ File ditambahkan ke staging area" -ForegroundColor Green

Write-Host ""
Write-Host "Langkah 3: Commit" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Yellow

$commitMessage = Read-Host "Masukkan commit message (atau tekan Enter untuk default)"
if ([string]::IsNullOrWhiteSpace($commitMessage)) {
    $commitMessage = "Initial commit: Bot Telegram Auto Sender"
}

git commit -m $commitMessage
Write-Host "✓ Commit berhasil dibuat" -ForegroundColor Green

Write-Host ""
Write-Host "Langkah 4: Setup Remote Repository" -ForegroundColor Yellow
Write-Host "----------------------------------------" -ForegroundColor Yellow
Write-Host ""
Write-Host "Sekarang buat repository di GitHub:" -ForegroundColor Cyan
Write-Host "  1. Buka https://github.com" -ForegroundColor White
Write-Host "  2. Klik '+' → 'New repository'" -ForegroundColor White
Write-Host "  3. Isi nama repository dan klik 'Create repository'" -ForegroundColor White
Write-Host "  4. JANGAN centang 'Initialize with README'" -ForegroundColor Yellow
Write-Host ""

$repoUrl = Read-Host "Masukkan URL repository GitHub (contoh: https://github.com/username/repo-name.git)"

if ([string]::IsNullOrWhiteSpace($repoUrl)) {
    Write-Host "⚠ URL repository kosong. Setup remote manual nanti." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Untuk menambahkan remote manual:" -ForegroundColor Cyan
    Write-Host "  git remote add origin <URL_REPOSITORY>" -ForegroundColor White
    Write-Host "  git branch -M main" -ForegroundColor White
    Write-Host "  git push -u origin main" -ForegroundColor White
} else {
    # Tambahkan remote
    git remote add origin $repoUrl 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Remote repository ditambahkan" -ForegroundColor Green
    } else {
        Write-Host "⚠ Remote mungkin sudah ada, coba update..." -ForegroundColor Yellow
        git remote set-url origin $repoUrl
        Write-Host "✓ Remote repository diupdate" -ForegroundColor Green
    }

    Write-Host ""
    Write-Host "Langkah 5: Push ke GitHub" -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow

    # Set branch ke main
    git branch -M main 2>$null

    # Push
    Write-Host "Mengirim ke GitHub..." -ForegroundColor Cyan
    git push -u origin main

    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "========================================" -ForegroundColor Green
        Write-Host "  ✓ Berhasil di-upload ke GitHub!" -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Green
        Write-Host ""
        Write-Host "Repository URL: $repoUrl" -ForegroundColor Cyan
    } else {
        Write-Host ""
        Write-Host "⚠ Ada masalah saat push. Cek error di atas." -ForegroundColor Yellow
        Write-Host "  Atau push manual dengan: git push -u origin main" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "Selesai! 🎉" -ForegroundColor Green

