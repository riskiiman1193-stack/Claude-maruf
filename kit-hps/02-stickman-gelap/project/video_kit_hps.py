"""Video Ads Kit HPS dan Persiapan Pengadaan untuk PPK — stickman gelap.
python3 work/video_kit_hps.py work/hps/words.json work/hps/voice.wav proj_kit_hps   (naskah: work/hps/naskah.txt)"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/studio-video"))
from stickman_lib import Video

v = Video(*sys.argv[1:4], tag="LKPP 3/2026")
at = v.at
v.potong(s1a=0, s1b=at("Alur"), s1c=at("Ada"), s2=at("Pertama"), s3=at("Kedua"), s4=at("Ketiga"), s5=at("Keempat"),
         s6a=at("Kelima"), s6b=at("HPS", 4), s6c=at("Begitu"), s7=at("Semuanya"), s8=at("Klik"))
v.css(".tln{width:220px;margin-left:-50px}.tln-m{font-size:40px;white-space:nowrap}.tln-s{margin-left:0;width:220px}")
LABEL = ["KAK &amp; SPEK", "KOMPONEN HPS", "SUMBER HARGA", "KONTRAK", "BUKTI AUDIT"]

v.hook_monitor("s1a", "PENYAMPAIAN KE UKPBJ", "Penyampaian Dokumen", [("Dokumen", "HPS"), ("Tujuan", "UKPBJ"), ("Status", "Siap kirim?")],
               "KIRIM KE UKPBJ", t_kursor=at("UKPBJ"), t_tahan=at("Tahan"))
v.linimasa("s1b", "ALUR REVIU", [("SPESIFIKASI", "KAK", at("reviu")), ("HPS", "harga", at("HPS", 2)), ("KONTRAK", "rancangan", at("kontrak"))],
           t_isi=at("Spesifikasi"), catatan="mengacu Peraturan LKPP 3/2026", t_catatan=at("LKPP"))
v.papan("s1c", "5 CEK WAJIB", "Sebelum Kirim HPS ke UKPBJ", LABEL, "4 biasanya diingat · 1 sering kelewat",
        t_kertas=at("lima"), t_centang=at("Empat"), t_sorot=at("Satu"), t_goyang=at("kelewat"))
v.status_antrean("s2", "01 · SPESIFIKASI &amp; KAK", [("ASPEK SPESIFIKASI", "TIDAK SIAP", True, at("spesifikasi") - .1, at("Sudah")),
                 ("ASPEK KAK", "SIAP", False, at("KAK"), at("berstatus"))], "status Siap atau Tidak Siap per aspek", t_peringatan=at("siap") - .15)
v.jemuran_hasil("s3", "02 · KOMPONEN HPS", [("TAK TERDUGA", "×", "tidak boleh di HPS", at("terduga")), ("LAIN-LAIN", "×", "tidak boleh di HPS", at("lain-lain")),
                ("PPh", "×", "tidak boleh di HPS", at("PPh"))], subjudul="bisa jadi temuan saat reviu")
v.satu_ke_banyak("s4", "03 · SUMBER HARGA", ("HPS", "Tiap angka"),
                 [("TANGGAL", at("angka")), ("PEMBANDING", at("punya")), ("BUKTI", at("bukti"))], t_centang=at("bukti") + .2)
v.jemuran_dokumen("s5", "04 · RANCANGAN KONTRAK", [("UANG MUKA", at("muka")), ("JAMINAN", at("jaminan")), ("DRAF KONTRAK", at("ada", 3))])
v.papan_callback("s6a", "05 · BUKTI AUDIT", "Sebelum Kirim HPS ke UKPBJ", LABEL, "BUKTI<br>AUDIT", t_maju=at("kelewat", 2), t_teks=at("bukti", 2))
v.menumpuk("s6b", "05 · BUKTI AUDIT", "BERKAS PERSIAPAN", "TERPISAH", ["HPS", "REVIU", "PA/KPA"], "tercecer!",
           t_cap=at("tersimpan"), t_jatuh=at("persetujuan"), t_teks=at("terpisah"), pile=6)
v.gedung_amplop("s6c", "05 · BUKTI AUDIT", "APIP", "Minta<br>Bukti", ("DICARI", "satu per satu"),
                t_amplop=at("APIP"), t_hilang=at("mencarinya"), t_register=at("satu", 2))
v.produk_folder("s7", "KIT HPS PPK", ["00 Mulai di Sini", "01 Reviu KAK", "02 HPS", "03 Rancangan Kontrak", "04 Penyampaian", "05 Alat Excel"],
                "Kit HPS dan Persiapan PPK", "Mengacu LKPP 3/2026",
                [("<b>20</b> dokumen Word", at("dokumen")), ("<b>3</b> alat Excel", at("alat")), ("siap edit", at("siap", 2))])
v.cta_kartu("s8", "CEK ISINYA", "Kit HPS dan Persiapan PPK", "Mengacu LKPP 3/2026", ("23 file", "siap edit"), ["20 Word", "3 Excel", "6 folder"],
            "Template &amp; draf siap edit. Sesuaikan dengan data anggaran dan kebijakan instansi.", "Lihat Isi Kitnya →",
            t_klik=at("tombol"), t_panah=at("bawah"))
v.build(key=["Tahan", "UKPBJ", "LKPP", "lima", "kelewat", "siap", "terduga", "PPh", "bukti", "jaminan", "audit", "APIP", "Kit", "Word", "Excel", "Klik", "sekarang"],
        cover=at("lima") + 1.0)
