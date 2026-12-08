# Video Ads Kit Pelaksanaan Kontrak PPK — Stickman Gelap 01

Dibuat 8 Des 2026 dengan skill `video-ads-stickman-gelap`.

## Ringkasan
- Produk: Kit Pelaksanaan Kontrak PPK (LKPP 3/2026), toko Sarang Sukses (Daekan)
- LP sumber fakta: V3, slug `kit-pelaksanaan-kontrak-ppk-v3` (id 257371be-1337-4f91-8d34-fed36bf8083a), status DRAFT saat video dibuat
- Format: animasi 2D faceless gelap, pola "5 hal wajib dicek, 1 paling sering kelewat"
- Output: 1080x1920, 30 fps, 51,3 detik, sekitar -13,5 LUFS
- Suara: ElevenLabs eleven_v4, voice Maliq Nganjuk (EIcz16yo4q5hJFhNay0n), 1 kali generate (2 take), take 1 dipakai tanpa perubahan tempo
- COVER_MS untuk thumbnail Meta Ads: 12364 (papan 5 cek, kertas 05 bertanda ?)
- Aturan: tanpa harga, tanpa "sekali bayar", semua fakta dari LP, disclaimer di kartu CTA

## Naskah (116 kata)
Mau tanda tangani pembayaran termin penyedia? Tahan dulu. Pelaksanaan kontrak kini mengacu ke Peraturan LKPP tiga tahun dua ribu dua puluh enam. Format lama sudah tertinggal. Ada lima hal wajib dicek. Empat biasanya diingat. Satu paling sering kelewat. Pertama, berita acara dan SPMK. Sesuai format terbaru? Kedua, progres lapangan. Sesuai, waspada, atau terlambat? Ketiga, uang muka dan jaminan. Batas berakhirnya mudah terlewat. Keempat, denda keterlambatan. Hitung dari permil di kontrak. Kelima, yang sering kelewat: register induk. Berkas tersebar di banyak tempat. Begitu APIP minta kronologi satu paket, kamu menyusunnya dari nol. Semuanya sudah disiapkan di Kit Pelaksanaan Kontrak PPK. Dua puluh delapan dokumen Word, dua alat Excel, siap edit. Klik tombol di bawah, cek isinya sekarang.

Prompt ElevenLabs memakai tag: [confident] di awal, [serious] sebelum "Tahan dulu" dan sebelum bab 5, [curious] sebelum "Satu paling sering kelewat", [warmly] sebelum produk, [excited] sebelum CTA.

## Peta scene
| Scene | Detik | Fungsi pustaka | Isi |
|---|---|---|---|
| s1a | 0,0-3,5 | hook_stempel | Stempel TAHAN DULU menghantam berita acara pembayaran termin |
| s1b | 3,5-10,4 | dua_pintu | LKPP 3/2026 (acuan baru) vs berita acara format lama (tertinggal) |
| s1c | 10,4-15,9 | papan | 5 cek wajib, kertas 05 bertanda ? |
| s2 | 15,9-19,8 | jemuran_dokumen | Berita acara, SPMK, format terbaru |
| s3 | 19,8-24,1 | jemuran_hasil | Status progres: sesuai, waspada, terlambat |
| s4 | 24,1-28,3 | linimasa | Uang muka, angsuran, jaminan berakhir |
| s5 | 28,3-31,9 | satu_ke_banyak | Permil kontrak menjadi hari telat, denda per hari, surat denda |
| s6a | 31,9-34,9 | papan_callback | Kertas 05 maju: REGISTER INDUK |
| s6b | 34,9-36,7 | menumpuk | Berkas kontrak tersebar lalu menumpuk |
| s6c | 36,7-40,8 | gedung_amplop | APIP minta kronologi, kamu menyusun dari nol |
| s7 | 40,8-47,8 | produk_folder | 6 folder, 28 dokumen Word, 2 alat Excel, siap edit |
| s8 | 47,8-51,3 | cta_kartu | CTA tanpa harga, disclaimer template dan draf siap edit |

## Catatan teknis
- Whisper tidak bisa diunduh di workspace (proxy), jadi timing kata memakai `subtitle/align_vo.py` (envelope energi + jeda, akurasi sekitar 0,15 detik). Cek sambil mendengar.
- Perubahan pada pustaka dibanding skill: `menumpuk(..., pile=9)` (parameter baru, jumlah kertas di tumpukan) dan override CSS `.tln` di skrip video agar label linimasa tidak terpotong. Salinan pustaka yang dipakai ada di `project/stickman_lib.py`.
- Lint HyperFrames: 0 error, 14 warning (nested_structure_needs_subcomposition, aman).
- Kredit ElevenLabs terpakai: 857 x 2 take.

## Yang perlu dicek manual
- Pelafalan SPMK, LKPP, APIP, permil (Claude tidak bisa mendengar audio).
- LP V3 belum dipublish saat video dibuat; video belum bisa dipakai iklan sebelum LP publish.
- Hasil performa: kolom di bawah diisi setelah iklan jalan.

## Performa
| Tanggal | Spend | CTR | CPC | Order | Catatan |
|---|---|---|---|---|---|
| | | | | | |
