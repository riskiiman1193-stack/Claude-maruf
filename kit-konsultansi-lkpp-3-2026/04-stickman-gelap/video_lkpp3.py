import os, sys; sys.path.insert(0, os.path.expanduser("~/studio-video"))
from stickman_lib import Video

# NASKAH (lihat work/naskah.txt). Sumber fakta: LP kit-konsultansi-lkpp-3-2026.
v = Video(*sys.argv[1:4], tag="LKPP 3/2026")
at = v.at
v.potong(s1a=0, s1b=at("Pedoman"), s1c=at("Ada"), s2=at("Pertama"), s3=at("Kedua"), s4=at("Ketiga"), s5=at("Keempat"),
         s6a=at("Kelima"), s6b=at("SBU"), s6c=at("Tanpa"), s7=at("Semuanya"), s8=at("Klik"))
LABEL = ["USULAN TEKNIS", "JADWAL AHLI", "REKAP BIAYA", "LAMPIRAN", "MASA BERLAKU"]

v.hook_stempel("s1a", "BERKAS PENAWARAN", "RANCANGAN", "Berkas Penawaran<br>Jasa Konsultansi", "dikirim",
               t_turun=at("penawaran"), t_tahan=at("Tahan"))
v.dua_pintu("s1b", "RUJUKAN BARU", ("Kerangka<br>berkas lama", "PERLU CEK"), ("Peraturan LKPP<br>3/2026", "RUJUKAN"),
            t_tanya=at("Pedoman"), t_kiri=at("pengadaan"), t_kanan=at("Peraturan"))
v.papan("s1c", "5 CEK WAJIB", "Sebelum Kirim Berkas Penawaran", LABEL, "4 biasanya diingat · 1 sering kelewat",
        t_kertas=at("lima"), t_centang=at("Empat"), t_sorot=at("Satu"), t_goyang=at("kelewat"))
v.satu_ke_banyak("s2", "01 · USULAN TEKNIS", ("KAK", "Acuan usulan"),
                 [("LINGKUP", at("usulan")), ("METODE", at("teknis")), ("KELUARAN", at("nyambung"))], t_centang=at("KAK"))
v.linimasa("s3", "02 · JADWAL AHLI", [("A", "paket 1", at("jadwal")), ("B", "paket 2", None), ("C", "paket 3", at("bentrok"))],
           t_isi=at("tidak"), catatan="jadwal tiap ahli tanpa tumpang tindih", t_catatan=at("bentrok"))
v.buku_besar("s4", "03 · REKAP BIAYA", "RINCIAN", "REKAP", ["Personel", "Nonpersonel", "Total"],
             t_garis=at("rekap"), t_centang=at("cocok"))
v.jemuran_dokumen("s5", "04 · LAMPIRAN", [("SURAT KESEDIAAN", at("kesediaan")), ("SURAT KUASA", at("kuasa")), ("BUKTI PENGALAMAN", at("pengalaman"))])
v.papan_callback("s6a", "05 · MASA BERLAKU", "Sebelum Kirim Berkas Penawaran", LABEL, "MASA<br>BERLAKU",
                 t_maju=at("kelewat", 2), t_teks=at("masa"))
v.jemuran_hasil("s6b", "05 · MASA BERLAKU", [("SBU", "?", "masa berlaku", at("SBU")), ("NPWP", "?", "masa berlaku", at("NPWP")),
                ("SERTIFIKAT AHLI", "?", "masa berlaku", at("sertifikat"))],
                subjudul="masing-masing punya masa berlaku sendiri", t_sub=at("punya"))
v.status_antrean("s6c", "05 · MASA BERLAKU", [("LEMBAR KENDALI", "BELUM ADA", True, at("lembar") - .1, at("kendali")),
                 ("VERSI TERBARU", "TIDAK JELAS", True, at("versi") - .1, at("terbaru"))],
                 "baru sadar saat berkas mau dikirim", t_peringatan=at("baru"))
v.produk_folder("s7", "KIT KONSULTANSI LKPP", ["00 Mulai di Sini", "01 Kualifikasi", "02 Usulan Teknis", "03 Biaya dan Jadwal", "04 Laporan Tagihan"],
                "Kit Konsultansi<br>LKPP 3/2026", "Peraturan LKPP 3/2026",
                [("<b>20</b> dokumen Word", at("dua", 3)), ("<b>3</b> alat Excel", at("tiga", 2)), ("siap edit", at("siap"))])
v.cta_kartu("s8", "CEK ISINYA", "Kit Konsultansi LKPP", "Peraturan LKPP 3/2026", ("23 file", "siap edit"), ["20 Word", "3 Excel", "siap edit"],
            "Template &amp; kalkulator isian, bukan jaminan menang seleksi, opini hukum, atau pajak.", "Lihat Isi Kitnya →",
            t_klik=at("tombol"), t_panah=at("bawah"))
v.build(key=["Tahan", "lima", "kelewat", "KAK", "bentrok", "cocok", "kendali", "legalitas", "SBU", "NPWP", "Kit", "Word", "Excel", "Klik", "sekarang", "LKPP"],
        cover=at("lima") + 1.5)
