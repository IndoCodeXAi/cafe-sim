# CAFE SIM — GAME DESIGN DOCUMENT
## Prototype Version 0.1 (dari Ibnu, 19 Desember 2026)

- Nama: Cafe Sim
- Genre: Cafe Simulator / Business Simulator, single player
- Platform: Android native, dibangun lewat GitHub Actions menjadi APK
- Engine: Godot 4.x, renderer Compatibility
- Perspektif: First Person
- Grafis: 3D retro low-poly terinspirasi era Nintendo 64 (karya orisinal)
- Kontrol: touchscreen — joystick kiri gerak, geser layar kanan kamera,
  tombol Interact, tombol Run, tombol Menu

## Konsep
Pekerja kantoran resign demi membangun bisnis kafe sendiri dari nol di desa
kecil yang tenang. Pemain mengelola kafe, melayani pelanggan, membuat
minuman, mengatur keuangan, dan mengembangkan bisnis hingga sukses.

## Lingkungan
Bangunan kafe, jalan desa, rumah penduduk, pepohonan, rerumputan,
perbukitan, area parkir sederhana.

## Gameplay
Berjalan bebas first person; buka/tutup pintu; hidupkan peralatan; layani
pelanggan; terima pesanan; buat makanan/minuman; serahkan pesanan; terima
uang; beli peralatan baru; dekorasi dan perluas kafe.

## Interaksi
Lihat objek dengan kamera, muncul petunjuk, tekan tombol Interact (Android)
atau E (PC). Objek: coffee machine, cash register, coffee cup, cafe door,
table, chair, refrigerator.

## Ekonomi
Uang dari pelanggan untuk bahan baku, mesin kopi, furnitur, menu baru,
perluasan bangunan, interior.

## Pelanggan
Datang → masuk → pesan → tunggu → pemain membuat → serahkan → bayar → pergi.

## Tahap bisnis
1. Small Cafe, 2. Growing Cafe, 3. Modern Cafe, 4. Popular Cafe,
5. Cafe Empire.

## Target prototype v0.1
Project Godot, renderer Compatibility, main menu, lingkungan kafe,
karakter first person, pergerakan, kontrol touchscreen, sistem interaksi,
mesin kopi interaktif, uji di Android (30–60 FPS).

## Urutan kerja (alur v5)
Aset 3D v1 dibuat dan disetujui Ibnu dulu → fondasi Godot + GitHub Actions
APK terbukti install → coding per milestone → playtest.
