[app]

# Judul aplikasi yang muncul di layar perangkat
title = ASA - Aplikasi Student Alarm

# Nama paket unik aplikasi
package.name = asastudylock
package.domain = org.asa

# Lokasi file main.py berada (titik artinya folder utama)
source.dir = .

# Jenis file yang ikut dimasukkan ke APK
source.include_exts = py,png,jpg,kv,atlas,json

# Versi aplikasi
version = 0.1

# Library Python yang wajib diinstal ke dalam APK
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,pyjnius

# Orientasi layar fleksibel (all = otomatis mengikuti posisi HP, tablet, maupun laptop)
orientation = portrait

# Layar penuh (0 = tetap tampilkan jam & baterai di atas)
fullscreen = 0

# Izin Android (Telepon Darurat & Penjadwalan)
android.permissions = CALL_PHONE,WAKE_LOCK,FOREGROUND_SERVICE,SCHEDULE_EXACT_ALARM

# Target versi Android SDK
android.api = 33
android.minapi = 24
android.ndk = 25b

# Otomatis menyetujui lisensi Android SDK saat build di GitHub
android.accept_sdk_license = True

# Arsitektur prosesor Android modern (64-bit)
android.archs = arm64-v8a

# Mengizinkan backup data aplikasi
android.allow_backup = True
p4a.branch = develop

[buildozer]

# Level log tampilan proses build (2 = tampilkan detail lengkap)
log_level = 2

# Peringatan jika dijalankan sebagai root (0 = matikan peringatan di server cloud)
warn_on_root = 0
