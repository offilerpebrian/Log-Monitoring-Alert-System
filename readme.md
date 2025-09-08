# 🔎 Log Monitoring & Alert System

Proyek ini adalah **mini Intrusion Detection System (IDS)** sederhana untuk memantau log server secara real-time.  
Script ini mendeteksi indikasi **brute force attack** berdasarkan jumlah gagal login dari IP yang sama dalam jangka waktu tertentu.

---

## 🚀 Fitur
- Memantau log file (`/var/log/auth.log` atau `access.log`).
- Deteksi brute force dengan threshold tertentu.
- Memberikan alert di console jika aktivitas mencurigakan terdeteksi.

---

## ⚙️ Instalasi & Cara Pakai

1. Clone repo atau simpan file:
   ```bash
   git clone https://github.com/username/log-monitor.git
   cd log-monitor
