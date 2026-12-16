# SALES

Dalam Codex, buka folder SALES dan taip “Semak prospek demo dan sediakan draf susulan”.
Codex menggunakan panduan AGENTS.md dan alat Python untuk menyusun prospek.
Skrip sahaja menggunakan peraturan tetap. Tiada penghantaran automatik.

## PowerShell

Dengan Python 3.13, jalankan `python -m venv .venv` sekali jika persekitaran belum wujud.
Tiada pakej tambahan diperlukan.

    .\.venv\Scripts\python.exe -m unittest -v
    .\.venv\Scripts\python.exe sales.py
    .\.venv\Scripts\python.exe sales.py --data

Arahan terakhir membaca data/prospek.csv dalam UTF-8. Contoh rekaan

    id,izin,minat,segera
    P01,ya,sebut_harga,ya
    P02,ya,maklumat,tidak
    P03,tidak,demo,ya

Gunakan ID samaran unik tanpa nama atau nombor telefon. Hanya izin ya membolehkan draf.
Minat yang diterima ialah sebut_harga, demo dan maklumat. Permintaan sebut harga
atau segera bernilai ya mendapat keutamaan tinggi. Minat lain perlu disemak.
Semak izin dan kandungan secara manual sebelum menghubungi pelanggan.

Repositori ini awam. Jangan masukkan data pelanggan ke Git.
Skrip Python berjalan secara tempatan. Jika menggunakan Codex, hasil alat
boleh diproses oleh perkhidmatan AI. Gunakan data yang dibenarkan sahaja.

## Alat Codex untuk Windows

Lihat [panduan pemasangan](setup/README.md) untuk 40 kemahiran Matt Pocock,
i-have-adhd, TokenEconomizer dan RTK. Alat ini pilihan untuk pengguna Codex.
