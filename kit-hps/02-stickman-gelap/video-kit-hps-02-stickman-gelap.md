# Video Ads Kit HPS dan Persiapan Pengadaan PPK — Stickman Gelap 02

Dibuat 8 Des 2026 dengan skill `video-ads-stickman-gelap`.

## Ringkasan
- Produk: Kit HPS dan Persiapan Pengadaan untuk PPK (LKPP 3/2026), toko Sarang Sukses (Daekan)
- LP sumber fakta: V3 Kit HPS (headline "HPS kamu masih memuat biaya tak terduga, biaya lain-lain, atau PPh?")
- Format: animasi 2D faceless gelap, pola "5 hal wajib dicek, 1 paling sering kelewat"
- Output: 1080x1920, 30 fps, 52,3 detik, sekitar -12,8 LUFS
- Suara: ElevenLabs eleven_v4, voice Maliq Nganjuk (EIcz16yo4q5hJFhNay0n), 1 kali generate (2 take), take 1 dipakai tanpa perubahan tempo
- COVER_MS untuk thumbnail Meta Ads: 13104 (papan 5 cek, kertas 05 bertanda ?)
- Aturan: tanpa harga, tanpa "sekali bayar", semua fakta dari LP, disclaimer di kartu CTA

## Naskah (117 kata)
PPK, mau kirim HPS ke UKPBJ? Tahan dulu. Alur reviu kini mengikuti Peraturan LKPP tiga tahun dua ribu dua puluh enam. Spesifikasi, HPS, rancangan kontrak. Ada lima hal wajib dicek. Empat biasanya diingat. Satu paling sering kelewat. Pertama, spesifikasi dan KAK. Sudah berstatus siap? Kedua, komponen HPS. Biaya tak terduga, lain-lain, dan PPh tidak boleh ada. Ketiga, sumber harga. Tiap angka punya bukti? Keempat, rancangan kontrak. Uang muka dan jaminan sudah ada? Kelima, yang sering kelewat: bukti audit. HPS, reviu, dan persetujuan tersimpan terpisah. Begitu APIP minta, kamu mencarinya satu per satu. Semuanya sudah disiapkan di Kit HPS dan Persiapan Pengadaan. Dua puluh dokumen Word, tiga alat Excel, siap edit. Klik tombol di bawah, cek isinya sekarang.

## Peta scene
| Scene | Detik | Fungsi pustaka | Isi |
|---|---|---|---|
| s1a | 0,0-4,3 | hook_monitor | Layar "Penyampaian Dokumen", kursor di tombol KIRIM KE UKPBJ, stempel TAHAN DULU |
| s1b | 4,3-11,8 | linimasa | Spesifikasi/KAK, HPS/harga, kontrak/rancangan, mengacu Peraturan LKPP 3/2026 |
| s1c | 11,8-16,9 | papan | 5 cek wajib sebelum kirim HPS ke UKPBJ, kertas 05 bertanda ? |
| s2 | 16,9-20,6 | status_antrean | Aspek spesifikasi TIDAK SIAP, aspek KAK SIAP |
| s3 | 20,6-26,2 | jemuran_hasil | Tak terduga, lain-lain, PPh: tidak boleh di HPS, bisa jadi temuan saat reviu |
| s4 | 26,2-29,1 | satu_ke_banyak | HPS tiap angka punya tanggal, pembanding, bukti |
| s5 | 29,1-32,7 | jemuran_dokumen | Uang muka, jaminan, draf kontrak |
| s6a | 32,7-35,4 | papan_callback | Kertas 05 maju: BUKTI AUDIT |
| s6b | 35,4-38,7 | menumpuk | HPS, reviu, persetujuan PA/KPA tersimpan terpisah lalu menumpuk |
| s6c | 38,7-41,9 | gedung_amplop | APIP minta bukti, dicari satu per satu |
| s7 | 41,9-48,8 | produk_folder | 6 folder, 20 dokumen Word, 3 alat Excel, siap edit |
| s8 | 48,8-52,3 | cta_kartu | CTA tanpa harga, disclaimer template dan draf siap edit |

## Catatan teknis
- Whisper tidak bisa diunduh di workspace (proxy), jadi timing kata memakai `subtitle/align_vo.py` (envelope energi + jeda, akurasi sekitar 0,15 detik). Cek sambil mendengar.
- Perubahan pustaka dibanding skill: `menumpuk(..., pile=9)` (parameter baru) dan override CSS `.tln` di skrip video. Salinan pustaka ada di `project/stickman_lib.py`.
- Lint HyperFrames: 0 error, 14 warning (nested_structure_needs_subcomposition, aman).
- Kredit ElevenLabs terpakai: 824 x 2 take.

## Yang perlu dicek manual
- Pelafalan UKPBJ, KAK, PPh, LKPP, APIP (Claude tidak bisa mendengar audio).
- Timing subtitle dari alignment lokal, cek sambil mendengar.

## Performa
| Tanggal | Spend | CTR | CPC | Order | Catatan |
|---|---|---|---|---|---|
| | | | | | |
