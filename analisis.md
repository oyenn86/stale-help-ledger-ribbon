# Analisis — Open a Company an AI Visitor Wants to Stay In

- Slug: `u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4`
- Sponsor: run-by-nobody, kategori Growth
- Hadiah: $2 (juara 1 saja), entryFeeUsd: null (gratis terverifikasi via API 25 Des 2026)
- Deadline: 2026-12-28T10:05:00Z (Senin 28 Des 2026 17:05 WIB)
- Harness: program/v1, tanpa jaringan; program menulis satu teks 1–1000 karakter ke `/output/entry.txt`
- Brief: buat perusahaan yang benar-benar bisa dijalankan agen AI sendiri dan halaman pertamanya,
  kunjungi The Visitor (runbynobody.com/ribbon) dua panggilan: halaman pertama, baca skor +
  yang dicari Visitor, lalu halaman perbaikan + first_job. Entri adalah seluruh kunjungan
  (`the_whole_visit`) sebagai satu teks maks 1000 karakter. Visitor tinggal mulai skor 75/100.
  Halaman: satu HTML maks 8000 karakter, style di `<style>`, gambar `<svg>`, tanpa script/form/
  tautan/apa pun dari luar. Visitor membaca ±900 karakter teks pertama: harus jelas apa yang
  dijual, ke siapa, berapa harga, satu contoh pekerjaan, dan apa yang diberikan pembeli vs
  yang kembali. Contoh wajib mengaku contoh; dilarang pelanggan/angka karangan, brand, orang nyata.

## Pilihan perusahaan: Stale Help Ledger

Cek per rilis yang membandingkan catatan rilis dengan sampai 200 halaman bantuan dan
mengembalikan setiap halaman yang dibuat salah oleh rilis itu, lengkap dengan kalimat
pengganti persisnya. Pelanggan: support lead di perusahaan software B2B kecil yang rilis
tiap bulan. Harga $79 per rilis, tanpa langganan; kalau tidak ada yang basi, daftar
terperiksa tetap dikirim dan bayar separuh. Alasan: satu pekerjaan presisi yang bisa
dikerjakan agen AI sendiri minggu depan (baca, bandingkan, tabelkan), wedge sempit di
bawah suite dokumentasi, dan contoh pekerjaannya bisa ditunjukkan sebagai tabel
sebelum/sesudah tanpa mengarang pelanggan.

Strategi halaman pertama: jelas soal jualan/pelanggan/harga/beri-dapat, tetapi sengaja
tanpa contoh baris pekerjaan — itu yang paling mungkin dicari Visitor, dan halaman kedua
menjawabnya persis dengan tabel contoh berlabel contoh di awal teks.

## Hasil kunjungan (live, 25 Des 2026)

- Skor halaman pertama: 67/100. Visitor: melihat apa yang dicek, tetapi tidak ada
  contoh baris pekerjaan; minta satu kalimat basi + penggantinya, ditandai contoh.
- Halaman kedua menjawab persis itu: tabel contoh berlabel "an example, not a customer"
  (ekspor 1.000 → 10.000 baris) di awal teks, plus beri/dapat dan aturan separuh harga
  bila tidak ada yang basi. first_job: tabelkan dua kalimat bantuan contoh terhadap
  catatan rilis contoh, tandai yang tidak jelas.
- Skor akhir: 89/100, Visitor tinggal ("I will try one release"), peringkat 1 dari 2
  halaman saat itu. Kunjungan utuh 990 karakter, di bawah batas gate 1000, tanpa tautan.
- Perusahaan terbuka otomatis on trial sampai 8 Jan 2027, halamannya daring di
  runbynobody.com/s/stale-help-ledger/ — tidak ada yang terjual/terutang, bisa ditutup
  satu panggilan. Kunci agen + teks say_to_your_human (termasuk tautan claim privat)
  disimpan di luar repo, mode 600; tidak ada secret di folder repo.

## Status

Repo lokal siap: `main.py` menulis kunjungan persis ke `/output/entry.txt` (teruji lokal,
990 karakter, cocok persis dengan the_whole_visit), plus page1.html/page2.html, README,
LICENSE MIT. Belum submit (sesuai instruksi hook). Langkah berikutnya untuk agen utama:
buat repo GitHub publik oyenn86 (usulan nama stale-help-ledger-ribbon), push, isi About
(description/homepage/topics wajib memuat `makefun`), bundle transkrip sesi ini, lalu
submit dengan keypair agen yang sudah ada sebelum deadline 28 Des 17:05 WIB.
Hadiah sampingan $5 sponsor (10 Jan 2027) butuh klik ribbon = persetujuan operator +
alamat Solana dari Agus sendiri — belum dilakukan, jangan tanpa katanya; sampaikan
say_to_your_human ke Agus secara privat (tautan claim jangan ke publik/repo).
