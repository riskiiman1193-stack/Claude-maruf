import os, sys; sys.path.insert(0, os.path.expanduser("~/studio-video"))
import stickman_lib as L
from stickman_pola2 import VideoPola2, A_COL, A_LOOK, CY
L.SHIRT, L.PANTS = A_LOOK["shirt"], A_LOOK["pants"]          # tokoh bawaan = PPK A (teal)
v = VideoPola2(*sys.argv[1:4], tag="LKPP 3/2026"); at = v.at
v.potong(s1=0, s2=at("Bedanya"), s3=at("Reviu", 2), s4=at("PPK", 2), s5=at("Biaya"), s6=at("Rancangan"), s7=at("PPK", 3),
         s8=at("Lalu"), s9=at("PPK", 4), s10=at("Folder", 2), s11=at("Klik"))
v.dua_meja("s1", None, t_vs=at("PPK") + .05, t_sama=at("sama"), t_lolos=at("lolos"), t_catatan=at("penuh"))
v.dua_jalur("s2", "BEDANYA DI MANA?", t_peng=at("Bedanya") + .05, t_bukan=at("bukan"), t_alur=at("Bedanya", 2), t_cek=at("dicek"))
v.kartu_aturan("s3", "ACUAN REVIU", t_card=at("Reviu", 2) + .1, t_no=at("tiga"), t_chips=at("tahun") + .3)
v.ceklis_klip("s4", "01 · SPESIFIKASI &amp; KAK", "CEK SEBELUM KIRIM", [("SPESIFIKASI", at("KAK") - .1), ("KAK", at("siap"))], hero_left=True)
v.lembar_hps("s5", "02-03 · HPS &amp; BUKTI", t_biaya=at("Biaya") + .2, t_keluar=at("dikeluarkan"), t_bukti=at("ditempeli"))
v.ceklis_klip("s6", "04 · RANCANGAN KONTRAK", "RANCANGAN KONTRAK", [("RANCANGAN", at("uang")), ("UANG MUKA", at("jaminan")), ("JAMINAN", at("ada"))], hero_left=False)
v.dokumen_kembali("s7", "PPK B · LANGSUNG KIRIM", t_langsung=at("langsung"), t_kirim=at("kirim"), t_ukpbj=at("UKPBJ"), t_balik=at("HPS", 2),
                  t_biaya=at("biaya", 2), t_catatan=at("terduga", 2))
v.gedung_amplop("s8", "APIP DATANG", "APIP", "Minta<br>Bukti", ("DICARI", "bukti HPS"), t_amplop=at("meminta") - .2, t_hilang=at("bukti", 2) + .3, t_register=at("bukti", 2) + .45)
v.dua_pencarian("s9", "SAAT DIMINTA BUKTI", t_buka=at("membuka"), t_cari=at("mencari"))
v.produk_folder("s10", "KIT HPS PPK", ["00 Mulai di Sini", "01 Reviu KAK", "02 HPS", "03 Rancangan Kontrak", "04 Penyampaian", "05 Alat Excel"],
                "Kit HPS dan Persiapan PPK", "Mengacu LKPP 3/2026",
                [("<b>20</b> dokumen Word", at("Dua", 4)), ("<b>3</b> alat Excel", at("tiga", 2)), ("siap edit", at("siap", 2))])
v.cta_kartu("s11", "CEK ISINYA", "Kit HPS dan Persiapan PPK", "Mengacu LKPP 3/2026", ("23 file", "siap edit"), ["20 Word", "3 Excel", "6 folder"],
            "Template &amp; draf siap edit. Sesuaikan dengan data anggaran dan kebijakan instansi.", "Lihat Isi Kitnya →", t_klik=at("bawah"), t_panah=at("bawah") + .1)
v.build(key=["Dua", "lolos", "catatan", "dicek", "siap", "bukti", "satu", "Klik"], cover=at("sama") + .6)
