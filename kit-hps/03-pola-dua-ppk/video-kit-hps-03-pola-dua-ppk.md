# Video Ads Kit HPS dan Persiapan Pengadaan PPK — Pola "Dua PPK, satu HPS" 03

Dibuat 8 Des 2026. Turunan skill `video-ads-stickman-gelap`, tetapi dengan POLA CERITA, palet, tokoh, dan suara berbeda dari video 02 (`../02-stickman-gelap`) supaya tidak dianggap kreatif mirip oleh Meta Andromeda.

## Ringkasan
- Produk: Kit HPS dan Persiapan Pengadaan untuk PPK (LKPP 3/2026), toko Sarang Sukses (Daekan)
- Sumber fakta: LP V3 Kit HPS. Skenario dua PPK adalah ilustrasi dan diberi label "*ilustrasi" di layar.
- Output: 1080x1920, 30 fps, 53,0 detik, -14,0 LUFS (loudnorm dua tahap dipasang setelah render, karena suara Dewi aslinya -21 LUFS)
- Suara: ElevenLabs eleven_v4, voice Dewi - Confident and Crisp (CSlPPC9GZWa8lANCoCbz), 1 kali generate (2 take, masing-masing 790 kredit), take 1 dipakai, jeda dirapatkan dan tempo 1,07 (55,4 detik menjadi 51,7 detik)
- COVER_MS untuk thumbnail Meta Ads: 3370 (dua PPK, dua HPS identik, tanda "=")
- Aturan: tanpa harga, tanpa "sekali bayar", disclaimer di kartu CTA

## Pembeda dari video 02 (anti-Andromeda)
| Aspek | Video 02 | Video 03 |
|---|---|---|
| Pola cerita | Hook stempel TAHAN DULU, 5 cek wajib, kertas 05 "?" | Dua PPK, satu HPS, hasil terbelah, lalu dijelaskan beda langkah cek |
| Latar | Hitam dengan sorot hangat | Indigo, tanpa lantai dan tanpa penonton |
| Aksen | Kuning | Cyan (merah dan hijau tetap untuk status) |
| Tokoh | Satu staf kemeja navy | Dua tokoh: PPK A kemeja teal, PPK B kemeja oranye, rambut dan kulit beda |
| Layout | Satu objek besar per scene, penonton di bawah | Dua lajur atas-bawah, papan klip, lembar HPS |
| Caption | Huruf kecil-besar di atas penonton | HURUF KAPITAL, posisi lebih bawah |
| Transisi dan kamera | Masuk dari kanan, drift horizontal | Bergantian zoom, naik, turun, kiri, kanan; kamera zoom pelan |
| Tag topik dan label bab | Tengah atas | Tag kanan atas, label bab kiri |
| Suara | Maliq Nganjuk (laki-laki) | Dewi (perempuan) |

## Naskah (117 kata)
Dua PPK. Satu HPS yang sama. Satu lolos reviu. Satu penuh catatan. Bedanya bukan di pengalaman. Bedanya di apa yang dicek sebelum mengirim. Reviu kini mengikuti Peraturan LKPP tiga tahun dua ribu dua puluh enam. PPK pertama mengecek dulu. Spesifikasi dan KAK, siap. Biaya tak terduga, lain-lain, dan PPh, dikeluarkan. Tiap harga ditempeli bukti. Rancangan kontrak, uang muka dan jaminan, sudah ada. PPK kedua langsung kirim ke UKPBJ. HPS itu masih memuat biaya tak terduga. Lalu APIP datang meminta bukti. PPK pertama membuka satu folder. PPK kedua mencari satu per satu. Folder itu sudah disiapkan di Kit HPS dan Persiapan Pengadaan. Dua puluh dokumen Word, tiga alat Excel, siap edit. Klik tombol di bawah, cek isinya sekarang.

Tag ElevenLabs: [confident] di awal, [curious] sebelum "Satu lolos reviu", [serious] sebelum "Bedanya bukan" dan sebelum "PPK kedua langsung kirim", [warmly] sebelum "Folder itu sudah disiapkan", [excited] sebelum CTA.

## Peta scene
| Scene | Detik | Fungsi | Isi |
|---|---|---|---|
| s1 | 0,0-6,3 | dua_meja (baru) | PPK A dan B, HPS identik, "=", stempel LOLOS REVIU vs sticky catatan merah |
| s2 | 6,3-10,9 | dua_jalur (baru) | "PENGALAMAN" dicoret, jalur SUSUN-CEK-KIRIM: A melewati CEK, B melompatinya |
| s3 | 10,9-15,4 | kartu_aturan (baru) | Peraturan LKPP 3/2026, alur reviu: spesifikasi, HPS, rancangan kontrak |
| s4 | 15,4-19,9 | ceklis_klip (baru) | Spesifikasi dan KAK dicentang |
| s5 | 19,9-25,6 | lembar_hps (baru) | Tak terduga, lain-lain, PPh keluar dari HPS; tiap harga ditempeli tanggal, pembanding, sumber |
| s6 | 25,6-29,0 | ceklis_klip (baru) | Rancangan kontrak, uang muka, jaminan |
| s7 | 29,0-34,8 | dokumen_kembali (baru) | PPK B langsung kirim ke UKPBJ, dokumen kembali dengan baris biaya tak terduga dilingkari merah |
| s8 | 34,8-37,0 | gedung_amplop (lama) | APIP datang meminta bukti |
| s9 | 37,0-42,1 | dua_pencarian (baru) | A membuka satu folder, B mencari satu per satu dengan kaca pembesar |
| s10 | 42,1-49,4 | produk_folder (lama) | 6 folder, 20 dokumen Word, 3 alat Excel, siap edit |
| s11 | 49,4-53,0 | cta_kartu (lama) | CTA tanpa harga, disclaimer |

## Catatan teknis
- Pustaka baru `project/stickman_pola2.py` (subclass `VideoPola2`): 7 scene baru, tema warna (peta THEME diterapkan ke index.html setelah build), transisi bergantian, tanpa penonton.
- Whisper tidak bisa diunduh di workspace, jadi timing kata memakai `subtitle/align_vo.py` (akurasi sekitar 0,15 detik).
- Lint HyperFrames: 0 error, 19 warning.
- `project/assets/voice.wav` adalah suara sebelum loudnorm. Kalau project dirender ulang, jalankan loudnorm (I=-14, TP=-1,5) pada mp4 hasilnya.
- Rambut PPK A tampak biru tua karena warna rambut ikut terpetakan oleh tema (tidak mengganggu).
- Kredit ElevenLabs terpakai: 790 x 2 take.

## Yang perlu dicek manual
- Pelafalan UKPBJ, KAK, PPh, LKPP, APIP, dan "HPS itu" (Claude tidak bisa mendengar audio).
- Timing subtitle dari alignment lokal, cek sambil mendengar.

## Performa
| Tanggal | Spend | CTR | CPC | Order | Catatan |
|---|---|---|---|---|---|
| | | | | | |
